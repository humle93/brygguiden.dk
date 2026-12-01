<?php
/**
 * Idempotent job- og revisionslager.
 *
 * Alle jobs gemmes i én option (autoload slået fra), så broen ikke kræver egne
 * databasetabeller. Samme job-id med samme body-hash giver samme svar uden at
 * handlingen køres igen; samme job-id med anden body afvises med 409.
 */

declare(strict_types=1);

if (!defined('ABSPATH')) {
    exit;
}

final class BG_Store
{
    public const JOBS_OPTION    = 'bg_bridge_jobs';
    public const AUDIT_OPTION   = 'bg_bridge_audit';
    public const PENDING_PREFIX = 'bg_bridge_pending_';

    private const MAX_JOBS  = 200;
    private const MAX_AUDIT = 500;

    public static function maybe_install(): void
    {
        if (get_option(self::JOBS_OPTION, null) === null) {
            add_option(self::JOBS_OPTION, [], '', 'no');
        }
        if (get_option(self::AUDIT_OPTION, null) === null) {
            add_option(self::AUDIT_OPTION, [], '', 'no');
        }
    }

    /** @return array<string, mixed>|null */
    public static function get_job(string $job_id): ?array
    {
        $jobs = get_option(self::JOBS_OPTION, []);
        if (!is_array($jobs) || !isset($jobs[$job_id])) {
            return null;
        }

        return is_array($jobs[$job_id]) ? $jobs[$job_id] : null;
    }

    /**
     * Gemmer et job og returnerer det gemte resultat, hvis jobbet allerede fandtes.
     *
     * @param array<string, mixed> $result
     * @return array{replayed: bool, job: array<string, mixed>}
     */
    public static function remember(string $job_id, string $body_hash, string $action, array $result): array
    {
        $jobs = get_option(self::JOBS_OPTION, []);
        if (!is_array($jobs)) {
            $jobs = [];
        }

        if (isset($jobs[$job_id])) {
            $existing = $jobs[$job_id];
            if (($existing['body_hash'] ?? '') === $body_hash) {
                return ['replayed' => true, 'job' => $existing];
            }

            return ['replayed' => true, 'job' => [
                'job_id'    => $job_id,
                'conflict'  => true,
                'state'     => 'conflict',
                'message'   => 'Job-id findes allerede med et andet indhold. Brug et nyt job-id.',
            ]];
        }

        $jobs[$job_id] = [
            'job_id'    => $job_id,
            'action'    => $action,
            'body_hash' => $body_hash,
            'state'     => $result['state'] ?? 'applied',
            'result'    => $result,
            'time'      => time(),
        ];

        if (count($jobs) > self::MAX_JOBS) {
            uasort($jobs, static fn (array $a, array $b): int => ($a['time'] ?? 0) <=> ($b['time'] ?? 0));
            $jobs = array_slice($jobs, -self::MAX_JOBS, null, true);
        }

        update_option(self::JOBS_OPTION, $jobs, 'no');

        return ['replayed' => false, 'job' => $jobs[$job_id]];
    }

    /**
     * Lager til indhold, der venter på godkendelse, fordi målsiden er live.
     *
     * @param array<string, mixed> $payload
     */
    public static function stage_pending(string $slug, string $content_hash, array $payload): void
    {
        update_option(self::PENDING_PREFIX . md5($slug), [
            'slug'         => $slug,
            'content_hash' => $content_hash,
            'payload'      => $payload,
            'time'         => time(),
        ], 'no');
    }

    /** @return array<string, mixed>|null */
    public static function get_pending(string $slug): ?array
    {
        $value = get_option(self::PENDING_PREFIX . md5($slug), null);

        return is_array($value) ? $value : null;
    }

    public static function clear_pending(string $slug): void
    {
        delete_option(self::PENDING_PREFIX . md5($slug));
    }

    /** @param array<string, mixed> $entry */
    public static function audit(string $action, array $entry): void
    {
        $log = get_option(self::AUDIT_OPTION, []);
        if (!is_array($log)) {
            $log = [];
        }

        $user = wp_get_current_user();
        $log[] = array_merge([
            'time'   => time(),
            'action' => $action,
            'user'   => $user && $user->exists() ? $user->user_login : 'unknown',
        ], $entry);

        if (count($log) > self::MAX_AUDIT) {
            $log = array_slice($log, -self::MAX_AUDIT);
        }

        update_option(self::AUDIT_OPTION, $log, 'no');
    }

    /** @return list<array<string, mixed>> */
    public static function audit_tail(int $limit = 20): array
    {
        $log = get_option(self::AUDIT_OPTION, []);

        return is_array($log) ? array_slice($log, -max(1, min(200, $limit))) : [];
    }
}
