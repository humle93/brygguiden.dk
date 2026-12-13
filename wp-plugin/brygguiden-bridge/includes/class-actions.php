<?php
/**
 * De handlinger broen må udføre. Alt er allowlistet — der findes ingen
 * vilkårlig PHP-eksekvering, i modsætning til et generisk kommando-endpoint.
 *
 * Publicering sker kun gennem publish_job med en gyldig godkendelsessignatur.
 */

declare(strict_types=1);

if (!defined('ABSPATH')) {
    exit;
}

final class BG_Actions
{
    /** Plugins broen må installere, hvis de mangler. Kun wp.org-slugs. */
    private const ALLOWED_PLUGINS = [
        'seo-by-rank-math' => 'Rank Math SEO',
        'complianz-gdpr'   => 'Complianz',
        'google-site-kit'  => 'Site Kit by Google',
    ];

    /** @return array<string, mixed> */
    public static function check_permissions(): array
    {
        $theme = wp_get_theme();
        $user  = wp_get_current_user();
        $active = (array) get_option('active_plugins', []);

        $plugins = [];
        foreach (self::ALLOWED_PLUGINS as $slug => $label) {
            $plugins[$slug] = [
                'label'    => $label,
                'installed' => self::plugin_installed($slug),
                'active'   => self::plugin_active($slug, $active),
            ];
        }

        return [
            'state'      => 'reported',
            'site'       => home_url(),
            'wp_version' => get_bloginfo('version'),
            'php_version' => PHP_VERSION,
            'user'       => $user && $user->exists() ? $user->user_login : null,
            'capabilities' => [
                'edit_posts'      => user_can($user, 'edit_posts'),
                'publish_posts'   => user_can($user, 'publish_posts'),
                'manage_options'  => user_can($user, 'manage_options'),
                'install_plugins' => user_can($user, 'install_plugins'),
            ],
            'plugins'    => $plugins,
            'theme'      => $theme ? $theme->get('Name') : null,
            'permalink'  => get_option('permalink_structure'),
            'sitemap_index' => (string) get_option('rank-math-options-sitemap'),
            'ads_txt'    => file_exists(ABSPATH . 'ads.txt'),
            'bridge_version' => BG_BRIDGE_VERSION,
        ];
    }

    /**
     * Installerer og aktiverer allowlistede plugins, der mangler.
     *
     * @return array<string, mixed>
     */
    public static function install_dependencies(): array
    {
        require_once ABSPATH . 'wp-admin/includes/file.php';
        require_once ABSPATH . 'wp-admin/includes/plugin.php';
        require_once ABSPATH . 'wp-admin/includes/class-wp-upgrader.php';

        $done = [];
        foreach (self::ALLOWED_PLUGINS as $slug => $label) {
            if (!self::plugin_installed($slug)) {
                $upgrader = new Plugin_Upgrader(new Automatic_Upgrader_Skin());
                $result   = $upgrader->install('https://downloads.wordpress.org/plugin/' . $slug . '.zip');
                $done[$slug] = ['installed' => $result === true, 'error' => is_wp_error($result) ? $result->get_error_message() : null];
            }
            if (self::plugin_installed($slug) && !self::plugin_active($slug, (array) get_option('active_plugins', []))) {
                $activated = activate_plugin(self::plugin_file($slug));
                $done[$slug]['activated'] = !is_wp_error($activated);
            }
        }

        return ['state' => 'applied', 'plugins' => $done];
    }

    /**
     * Idempotente indstillinger, som ellers gøres i hånden.
     *
     * @return array<string, mixed>
     */
    public static function ensure_options(): array
    {
        $changed = [];

        if (get_option('permalink_structure') !== '/%postname%/') {
            update_option('permalink_structure', '/%postname%/');
            $changed[] = 'permalink_structure';
        }

        $sitemap = get_option('rank-math-options-sitemap');
        if (is_array($sitemap) && ($sitemap['pt_post_sitemap'] ?? null) !== 'on') {
            $sitemap['pt_post_sitemap'] = 'on';
            update_option('rank-math-options-sitemap', $sitemap);
            $changed[] = 'pt_post_sitemap';
            $changed[] = 'sitemap_cache_invalidated';
        }

        if (class_exists('\\RankMath\\Sitemap\\Cache')) {
            \RankMath\Sitemap\Cache::invalidate_storage();
        }

        flush_rewrite_rules(false);

        return ['state' => 'applied', 'changed' => $changed];
    }

    /**
     * Skriver ads.txt, men accepterer kun velformede google-linjer.
     *
     * @return array<string, mixed>
     */
    public static function write_ads_txt(array $payload): array
    {
        $content = trim((string) ($payload['content'] ?? ''));
        if ($content === '') {
            return ['state' => 'rejected', 'error' => 'Tom ads.txt afvist.'];
        }

        $lines = preg_split('/\R/', $content) ?: [];
        foreach ($lines as $line) {
            $line = trim($line);
            if ($line === '' || str_starts_with($line, '#')) {
                continue;
            }
            if (!preg_match('/^google\.com,\s*pub-\d{10,},\s*DIRECT,\s*f08c47fec0942fa0$/', $line)) {
                return ['state' => 'rejected', 'error' => 'Linje matcher ikke google-formatet: ' . $line];
            }
        }

        $path = ABSPATH . 'ads.txt';
        $ok   = file_put_contents($path, $content . "\n");

        return [
            'state'  => $ok === false ? 'failed' : 'applied',
            'path'   => $path,
            'bytes'  => $ok === false ? 0 : (int) $ok,
        ];
    }

    /**
     * Opretter eller opdaterer en kladde. Rører aldrig en publiceret side:
     * der lægges i stedet et forslag, som kræver signeret godkendelse.
     *
     * @return array<string, mixed>
     */
    public static function import_draft(array $payload, string $job_id): array
    {
        $slug    = sanitize_title((string) ($payload['slug'] ?? ''));
        $title   = trim((string) ($payload['title'] ?? ''));
        $content = (string) ($payload['content_html'] ?? '');

        $error = self::validate($slug, $title, $content);
        if ($error !== null) {
            return ['state' => 'rejected', 'error' => $error];
        }

        $content_hash = hash('sha256', $content);
        $existing     = get_page_by_path($slug, OBJECT, ['post', 'page']);

        if ($existing instanceof WP_Post && $existing->post_status === 'publish') {
            BG_Store::stage_pending($slug, $content_hash, [
                'title'   => $title,
                'content' => $content,
                'meta'    => self::meta($payload),
                'job_id'  => $job_id,
            ]);

            return [
                'state'             => 'awaiting_approval',
                'post_id'           => $existing->ID,
                'slug'              => $slug,
                'content_hash'      => $content_hash,
                'approval_required' => true,
                'message'           => 'Målsiden er publiceret. Indholdet er lagt i karantæne indtil en signeret godkendelse foreligger.',
            ];
        }

        $data = [
            'post_title'   => $title,
            'post_name'    => $slug,
            'post_content' => $content,
            'post_status'  => 'draft',
            'post_type'    => $existing instanceof WP_Post ? $existing->post_type : 'post',
        ];

        if ($existing instanceof WP_Post) {
            $data['ID'] = $existing->ID;
            $post_id    = wp_update_post($data, true);
            $state      = 'draft_updated';
        } else {
            $post_id = wp_insert_post($data, true);
            $state   = 'draft_created';
        }

        if (is_wp_error($post_id)) {
            return ['state' => 'failed', 'error' => $post_id->get_error_message()];
        }

        foreach (self::meta($payload) as $key => $value) {
            if ($value !== '') {
                update_post_meta((int) $post_id, $key, $value);
            }
        }

        BG_Store::stage_pending($slug, $content_hash, [
            'title'   => $title,
            'content' => $content,
            'meta'    => self::meta($payload),
            'job_id'  => $job_id,
        ]);

        return [
            'state'        => $state,
            'post_id'      => (int) $post_id,
            'slug'         => $slug,
            'content_hash' => $content_hash,
            'preview'      => get_preview_post_link((int) $post_id),
            'status'       => 'draft',
        ];
    }

    /**
     * Publicerer et afventende forslag. Kræver godkendelsessignatur.
     *
     * @return array<string, mixed>
     */
    public static function publish_job(array $payload, string $job_id, string $approval): array
    {
        $slug         = sanitize_title((string) ($payload['slug'] ?? ''));
        $content_hash = (string) ($payload['content_hash'] ?? '');

        $check = BG_Auth::verify_approval($job_id, $content_hash, $approval);
        if (is_wp_error($check)) {
            return ['state' => 'forbidden', 'error' => $check->get_error_message()];
        }

        $pending = BG_Store::get_pending($slug);
        if ($pending === null) {
            return ['state' => 'rejected', 'error' => 'Intet afventende forslag for slug: ' . $slug];
        }
        if (($pending['content_hash'] ?? '') !== $content_hash) {
            return ['state' => 'rejected', 'error' => 'content_hash matcher ikke det afventende forslag.'];
        }

        $post = get_page_by_path($slug, OBJECT, ['post', 'page']);
        if (!$post instanceof WP_Post) {
            return ['state' => 'rejected', 'error' => 'Målsiden findes ikke længere.'];
        }

        $updated = wp_update_post([
            'ID'           => $post->ID,
            'post_title'   => (string) ($pending['payload']['title'] ?? $post->post_title),
            'post_content' => (string) ($pending['payload']['content'] ?? ''),
            'post_status'  => 'publish',
        ], true);

        if (is_wp_error($updated)) {
            return ['state' => 'failed', 'error' => $updated->get_error_message()];
        }

        foreach ((array) ($pending['payload']['meta'] ?? []) as $key => $value) {
            if ($value !== '') {
                update_post_meta($post->ID, $key, $value);
            }
        }

        BG_Store::clear_pending($slug);

        return ['state' => 'published', 'post_id' => $post->ID, 'permalink' => get_permalink($post->ID)];
    }

    /** @return array<string, mixed> */
    public static function report(array $payload): array
    {
        $job_id = (string) ($payload['job_id'] ?? '');
        $job    = $job_id === '' ? null : BG_Store::get_job($job_id);

        return [
            'state' => 'reported',
            'job'   => $job,
            'audit' => BG_Store::audit_tail((int) ($payload['limit'] ?? 20)),
        ];
    }

    /** @return array<string, string> */
    private static function meta(array $payload): array
    {
        return [
            'rank_math_title'         => (string) ($payload['rank_math_title'] ?? ''),
            'rank_math_description'   => (string) ($payload['meta_description'] ?? ''),
            'rank_math_focus_keyword' => (string) ($payload['focus_keyword'] ?? ''),
        ];
    }

    private static function validate(string $slug, string $title, string $content): ?string
    {
        if ($slug === '' || $title === '' || trim($content) === '') {
            return 'slug, title og content_html er påkrævet.';
        }
        if (preg_match('/\[\[|\{\{/', $content)) {
            return 'Indholdet indeholder pladsholdere ([[…]] eller {{…}}).';
        }

        return null;
    }

    private static function plugin_file(string $slug): string
    {
        return $slug . '/' . $slug . '.php';
    }

    private static function plugin_installed(string $slug): bool
    {
        return file_exists(WP_PLUGIN_DIR . '/' . $slug);
    }

    /** @param list<string> $active */
    private static function plugin_active(string $slug, array $active): bool
    {
        foreach ($active as $file) {
            if (str_starts_with((string) $file, $slug . '/')) {
                return true;
            }
        }

        return false;
    }
}
