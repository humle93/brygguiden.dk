<?php
/**
 * Underskrift, replay-værn og rettighedsgating for Brygguiden Bridge.
 *
 * Signaturformat (hex, lowercase):
 *   hmac_sha256(secret, "<unix-timestamp>\n<raw request body>")
 * Godkendelse af publicering:
 *   hmac_sha256(secret, "approve:<job_id>:<content_hash>")
 */

declare(strict_types=1);

if (!defined('ABSPATH')) {
    exit;
}

final class BG_Auth
{
    /**
     * Verificerer underskrift og tidsvindue.
     *
     * @return true|WP_Error
     */
    public static function verify(WP_REST_Request $request)
    {
        $secret = bg_bridge_secret();
        if ($secret === '') {
            return new WP_Error('bg_no_secret', 'BRIDGE_SECRET er ikke sat i wp-config.php.', ['status' => 500]);
        }

        $timestamp = (string) $request->get_header('x-bg-timestamp');
        $signature = (string) $request->get_header('x-bg-signature');
        $job_id    = (string) $request->get_header('x-bg-job');

        if ($timestamp === '' || $signature === '' || $job_id === '') {
            return new WP_Error('bg_missing_auth', 'Mangler X-BG-Timestamp, X-BG-Signature eller X-BG-Job.', ['status' => 401]);
        }

        if (!ctype_digit($timestamp)) {
            return new WP_Error('bg_bad_timestamp', 'Tidsstempel skal være unix-sekunder.', ['status' => 401]);
        }

        if (abs(time() - (int) $timestamp) > BG_BRIDGE_SKEW) {
            return new WP_Error('bg_expired', 'Tidsstempel uden for det tilladte vindue.', ['status' => 401]);
        }

        $expected = hash_hmac('sha256', $timestamp . "\n" . $request->get_body(), $secret);
        if (!hash_equals($expected, strtolower($signature))) {
            return new WP_Error('bg_bad_signature', 'Underskriften matcher ikke.', ['status' => 401]);
        }

        return true;
    }

    /**
     * Verificerer en udtrykkelig publiceringsgodkendelse.
     *
     * @return true|WP_Error
     */
    public static function verify_approval(string $job_id, string $content_hash, string $approval)
    {
        $secret = bg_bridge_secret();
        if ($secret === '') {
            return new WP_Error('bg_no_secret', 'BRIDGE_SECRET er ikke sat i wp-config.php.', ['status' => 500]);
        }

        if ($job_id === '' || $content_hash === '' || $approval === '') {
            return new WP_Error('bg_missing_approval', 'Publicering kræver job-id, content_hash og godkendelsessignatur.', ['status' => 403]);
        }

        $expected = hash_hmac('sha256', 'approve:' . $job_id . ':' . $content_hash, $secret);
        if (!hash_equals($expected, strtolower($approval))) {
            return new WP_Error('bg_bad_approval', 'Godkendelsessignaturen matcher ikke.', ['status' => 403]);
        }

        return true;
    }

    /**
     * Kræver en bestemt capability for den aktuelle bruger.
     *
     * @return true|WP_Error
     */
    public static function require_cap(string $capability)
    {
        $user = wp_get_current_user();
        if (!$user || !$user->exists()) {
            return new WP_Error('bg_not_logged_in', 'Applikationsadgangskoden gav ingen bruger.', ['status' => 401]);
        }
        if (!user_can($user, $capability)) {
            return new WP_Error(
                'bg_forbidden',
                sprintf('Brugeren %s mangler capability: %s.', $user->user_login, $capability),
                ['status' => 403]
            );
        }

        return true;
    }
}
