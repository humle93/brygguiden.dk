<?php
/**
 * Plugin Name: Brygguiden omdirigeringer
 * Description: Permanente 301-omdirigeringer for gamle Brygguiden-adresser.
 * Version: 1.0.0
 *
 * Installeres som mu-plugin (wp-content/mu-plugins/brygguiden-redirects.php),
 * så den virker uden at være aktiveret i admin.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

/**
 * Kortlægger gamle stier til deres nye mål.
 *
 * @return array<string, string>
 */
function brygguiden_redirect_map() {
	return array(
		'om-kaffeguiden' => '/om-brygguiden/',
	);
}

add_action(
	'template_redirect',
	function () {
		$request = isset( $_SERVER['REQUEST_URI'] ) ? wp_unslash( $_SERVER['REQUEST_URI'] ) : '';
		$path    = trim( (string) wp_parse_url( $request, PHP_URL_PATH ), '/' );

		foreach ( brygguiden_redirect_map() as $from => $to ) {
			if ( $path === $from ) {
				wp_safe_redirect( home_url( $to ), 301 );
				exit;
			}
		}
	},
	1
);
