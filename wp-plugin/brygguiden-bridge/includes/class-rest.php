<?php
/**
 * REST-laget: /wp-json/brygguiden/v1/jobs og /audit.
 *
 * Alle kald kræver HMAC-signatur, tidsstempel inden for vinduet og et job-id.
 * Samme job-id + samme body giver samme svar uden at handlingen køres igen.
 */

declare(strict_types=1);

if (!defined('ABSPATH')) {
    exit;
}

final class BG_REST
{
    /** @var array<string, string> */
    private const CAPABILITIES = [
        'check_permissions'   => 'edit_posts',
        'import_draft'        => 'edit_posts',
        'publish_job'         => 'publish_posts',
        'ensure_options'      => 'manage_options',
        'write_ads_txt'       => 'manage_options',
        'install_dependencies' => 'install_plugins',
        'report'              => 'edit_posts',
    ];

    public static function register(): void
    {
        register_rest_route(BG_BRIDGE_NS, '/jobs', [
            'methods'             => 'POST',
            'callback'            => [self::class, 'handle_job'],
            'permission_callback' => [self::class, 'permission'],
        ]);

        register_rest_route(BG_BRIDGE_NS, '/jobs/(?P<job_id>[a-zA-Z0-9_-]{6,64})', [
            'methods'             => 'GET',
            'callback'            => [self::class, 'get_job'],
            'permission_callback' => [self::class, 'permission'],
        ]);

        register_rest_route(BG_BRIDGE_NS, '/audit', [
            'methods'             => 'GET',
            'callback'            => [self::class, 'get_audit'],
            'permission_callback' => [self::class, 'permission'],
        ]);
    }

    /** @return true|WP_Error */
    public static function permission(WP_REST_Request $request)
    {
        $auth = BG_Auth::verify($request);
        if (is_wp_error($auth)) {
            return $auth;
        }

        return BG_Auth::require_cap('edit_posts');
    }

    /** @return WP_REST_Response|WP_Error */
    public static function handle_job(WP_REST_Request $request)
    {
        $auth = BG_Auth::verify($request);
        if (is_wp_error($auth)) {
            return $auth;
        }

        $body = json_decode($request->get_body(), true);
        if (!is_array($body) || !isset($body['action'])) {
            return new WP_Error('bg_bad_body', 'Body skal være JSON med feltet action.', ['status' => 422]);
        }

        $action  = (string) $body['action'];
        $payload = is_array($body['payload'] ?? null) ? $body['payload'] : [];
        $job_id  = (string) $request->get_header('x-bg-job');

        if (!preg_match('/^[a-zA-Z0-9_-]{6,64}$/', $job_id)) {
            return new WP_Error('bg_bad_job_id', 'X-BG-Job skal være 6-64 tegn [a-zA-Z0-9_-].', ['status' => 422]);
        }

        if (!isset(self::CAPABILITIES[$action])) {
            return new WP_Error('bg_unknown_action', 'Ukendt handling: ' . $action, ['status' => 422]);
        }

        $cap_check = BG_Auth::require_cap(self::CAPABILITIES[$action]);
        if (is_wp_error($cap_check)) {
            return $cap_check;
        }

        $body_hash = hash('sha256', $request->get_body());
        $existing  = BG_Store::get_job($job_id);
        if ($existing !== null) {
            if (($existing['body_hash'] ?? '') === $body_hash) {
                return rest_ensure_response(array_merge(
                    ['ok' => true, 'replayed' => true, 'job_id' => $job_id],
                    (array) ($existing['result'] ?? [])
                ));
            }

            return new WP_Error('bg_job_conflict', 'Job-id findes med et andet indhold.', ['status' => 409]);
        }

        $approval = (string) $request->get_header('x-bg-approval');

        switch ($action) {
            case 'check_permissions':
                $result = BG_Actions::check_permissions();
                break;
            case 'install_dependencies':
                $result = BG_Actions::install_dependencies();
                break;
            case 'ensure_options':
                $result = BG_Actions::ensure_options();
                break;
            case 'write_ads_txt':
                $result = BG_Actions::write_ads_txt($payload);
                break;
            case 'import_draft':
                $result = BG_Actions::import_draft($payload, $job_id);
                break;
            case 'publish_job':
                $result = BG_Actions::publish_job($payload, $job_id, $approval);
                break;
            default:
                $result = BG_Actions::report($payload);
                break;
        }

        BG_Store::remember($job_id, $body_hash, $action, $result);
        BG_Store::audit($action, ['job_id' => $job_id, 'state' => $result['state'] ?? 'unknown', 'slug' => $payload['slug'] ?? null]);

        $status = ($result['state'] ?? '') === 'forbidden' ? 403 : 200;

        return new WP_REST_Response(array_merge(['ok' => $status === 200, 'job_id' => $job_id, 'replayed' => false], $result), $status);
    }

    /** @return WP_REST_Response|WP_Error */
    public static function get_job(WP_REST_Request $request)
    {
        $auth = BG_Auth::verify($request);
        if (is_wp_error($auth)) {
            return $auth;
        }

        $job = BG_Store::get_job((string) $request['job_id']);
        if ($job === null) {
            return new WP_Error('bg_not_found', 'Jobbet findes ikke.', ['status' => 404]);
        }

        return rest_ensure_response(['ok' => true, 'job' => $job]);
    }

    /** @return WP_REST_Response|WP_Error */
    public static function get_audit(WP_REST_Request $request)
    {
        $auth = BG_Auth::verify($request);
        if (is_wp_error($auth)) {
            return $auth;
        }

        $limit = (int) $request->get_param('limit');

        return rest_ensure_response(['ok' => true, 'audit' => BG_Store::audit_tail($limit > 0 ? $limit : 20)]);
    }
}
