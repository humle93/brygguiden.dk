<?php
/**
 * Plugin Name: Brygguiden Bridge
 * Description: Sikker bro mellem Command Center og WordPress: idempotente jobs, tilladelsesrapport, installationer og kladde-import. Publicerer aldrig uden signeret godkendelse.
 * Version: 0.2.0
 * Requires PHP: 8.2
 * Author: Brygguiden
 * Text Domain: brygguiden-bridge
 *
 * Installeres som MU-plugin: wp-content/mu-plugins/brygguiden-bridge/
 * Hemmeligheden lægges i wp-config.php som BRIDGE_SECRET og må aldrig i repoet.
 *
 * Kontrakten står i docs/BRIDGE-CONTRACT.md.
 */

declare(strict_types=1);

if (!defined('ABSPATH')) {
    exit;
}

define('BG_BRIDGE_VERSION', '0.2.0');
define('BG_BRIDGE_DIR', __DIR__);
define('BG_BRIDGE_NS', 'brygguiden/v1');

/** Maksimal tidsforskydning i sekunder mellem klient og server. */
define('BG_BRIDGE_SKEW', 300);

require_once BG_BRIDGE_DIR . '/includes/class-auth.php';
require_once BG_BRIDGE_DIR . '/includes/class-store.php';
require_once BG_BRIDGE_DIR . '/includes/class-actions.php';
require_once BG_BRIDGE_DIR . '/includes/class-rest.php';

add_action('rest_api_init', static function (): void {
    BG_Store::maybe_install();
    BG_REST::register();
});

/**
 * Hjælper til at hente hemmeligheden. Kilden er wp-config.php, aldrig databasen,
 * så et database-dump ikke lækker broens nøgle.
 */
function bg_bridge_secret(): string
{
    if (defined('BRIDGE_SECRET') && is_string(BRIDGE_SECRET) && BRIDGE_SECRET !== '') {
        return BRIDGE_SECRET;
    }

    return '';
}
