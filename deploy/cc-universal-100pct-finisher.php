<?php
/**
 * Plugin Name: CC Universal 100% Site Finisher (SEO, GEO, AEO, Security & Shop-Cleanup)
 * Description: Sikrer 301-redirects væk fra gamle /shop/-URL'er, fjerner døde chatbot-shortcodes, sætter sikkerhedsheaders (mod blacklist false-positives), håndhæver affiliate rel-attributter og leverer Zero-CLS svarboks/tabel-CSS. Rører ALDRIG Novamira.
 * Version: 1.2.0
 * Author: Editorial Infrastructure
 */

if (!defined('ABSPATH')) {
    exit;
}

add_action('send_headers', function () {
    if (headers_sent()) {
        return;
    }
    header('X-Content-Type-Options: nosniff');
    header('X-Frame-Options: SAMEORIGIN');
    header('Referrer-Policy: strict-origin-when-cross-origin');
    header('Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=()');
    if (is_ssl()) {
        header('Strict-Transport-Security: max-age=31536000');
    }
});

add_action('init', function () {
    $uri = isset($_SERVER['REQUEST_URI']) ? strtok((string) $_SERVER['REQUEST_URI'], '?') : '';
    if ($uri === '/.well-known/security.txt') {
        status_header(200);
        header('Content-Type: text/plain; charset=utf-8');
        $host = parse_url(home_url(), PHP_URL_HOST) ?: 'localhost';
        echo "Contact: mailto:kontakt@" . $host . "\n";
        echo "Expires: 2027-11-30T23:59:59.000Z\n";
        echo "Preferred-Languages: da, en\n";
        echo "Canonical: https://" . $host . "/.well-known/security.txt\n";
        exit;
    }

    $retired_prefixes = array('/shop', '/cart', '/checkout', '/my-account', '/product/', '/product-category/', '/vare/', '/produkt-kategori/');
    $lower_uri = strtolower(rtrim($uri, '/'));
    foreach ($retired_prefixes as $prefix) {
        $clean_p = rtrim($prefix, '/');
        if ($lower_uri === $clean_p || strpos($lower_uri . '/', $clean_p . '/') === 0) {
            wp_safe_redirect(home_url('/'), 301);
            exit;
        }
    }
}, 1);

add_filter('the_content', function ($content) {
    if (!is_string($content) || $content === '') {
        return $content;
    }
    $content = preg_replace('/\[mwai_[^\]]*\]/i', '', $content);

    $tags = new WP_HTML_Tag_Processor($content);
    while ($tags->next_tag('a')) {
        $href = $tags->get_attribute('href');
        if (!is_string($href) || !str_starts_with((string) wp_parse_url($href, PHP_URL_PATH), '/go/')) {
            continue;
        }
        $rel = preg_split('/\s+/', trim((string) $tags->get_attribute('rel')), -1, PREG_SPLIT_NO_EMPTY);
        $tags->set_attribute('rel', implode(' ', array_unique(array_merge($rel, ['sponsored', 'noopener', 'noreferrer']))));
        $tags->set_attribute('target', '_blank');
    }
    return $tags->get_updated_html();
}, 20);

add_action('template_redirect', function () {
    if (!in_array($_SERVER['REQUEST_METHOD'] ?? '', ['GET', 'HEAD'], true)) {
        return;
    }
    if (is_404() && rtrim((string) wp_parse_url($_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH), '/') === '/kaffeabonnementer') {
        wp_safe_redirect(home_url('/kaffeabonnement/'), 301);
        exit;
    }
}, 1);

add_filter('wp_redirect_status', function ($status, $location) {
    $path = wp_parse_url($_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH);
    if ($status === 302 && in_array($_SERVER['REQUEST_METHOD'] ?? '', ['GET', 'HEAD'], true)
        && preg_match('~^/go/[a-z0-9-]+/?$~', (string) $path)
        && wp_parse_url($location, PHP_URL_HOST) === 'www.partner-ads.com') {
        return 307;
    }
    return $status;
}, 99, 2);

add_action('wp_head', function () {
    echo '<style id="cc-universal-aeo-css">
    .affiliate-disclosure{font-size:.86rem;color:#57534e;background:#f5f5f4;border-left:3px solid #78716c;padding:.55rem .85rem;margin:0 0 1.15rem;border-radius:6px}
    .bg-brew-box,.ps-answer-box,.ws-answer-box,.sg-answer-box,.dk-answer-box{padding:1.05rem 1.2rem;margin:0 0 1.5rem;border-radius:10px;border-left:5px solid #0f766e;background:#f0fdfa;color:#134e4a;line-height:1.55}
    .bg-brew-box{border-left-color:#6f4e37;background:#faf6f2;color:#1f1a17}
    .ps-answer-box{border-left-color:#b91c1c;background:#fef2f2;color:#1c1917}
    .ws-answer-box{border-left-color:#991b1b;background:#18181b;color:#f4f4f5}
    .sg-answer-box{border-left-color:#92400e;background:#fffbeb;color:#1c1917}
    .entry-content table,article table{width:100%;border-collapse:collapse;margin:1.25rem 0;font-size:.94rem;display:block;overflow-x:auto}
    .entry-content th,.entry-content td,article th,article td{border:1px solid #d6d3d1;padding:.6rem .75rem;text-align:left;vertical-align:top}
    .entry-content th,article th{background:#f5f5f4;font-weight:700}
    .ip-disclaimer,.references{font-size:.86rem;color:#57534e;margin-top:2rem;padding-top:1rem;border-top:1px solid #e7e5e4}
    </style>' . "\n";
}, 15);
