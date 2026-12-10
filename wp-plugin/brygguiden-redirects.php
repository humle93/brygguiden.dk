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
		'om-kaffeguiden'                        => '/om-brygguiden/',
		'affiliate'                             => '/affiliate-og-reklame/',
		'privatlivspolitik'                     => '/privatliv-og-cookies/',
		'kaffekvaern'                           => '/kaffekvaern-til-filterkaffe/',
		'kaffeboenner'                          => '/supermarkedskaffe-vs-friskristet/',
		'espresso'                              => '/espressomaskine/',
		'begynder-setup-hjemmebarista'          => '/guides-oversigt/',
		'wilfa-bodum-sage-delonghi-kaffekvaern' => '/kaffekvaern-til-filterkaffe/',
		'guides/espresso'                       => '/espressomaskine/',
	);
}

add_action(
	'template_redirect',
	function () {
		$request = isset( $_SERVER['REQUEST_URI'] ) ? wp_unslash( $_SERVER['REQUEST_URI'] ) : '';
		$path    = trim( (string) wp_parse_url( $request, PHP_URL_PATH ), '/' );
		$map     = brygguiden_redirect_map();

		if ( isset( $map[ $path ] ) ) {
			wp_safe_redirect( home_url( $map[ $path ] ), 301 );
			exit;
		}

		if ( str_starts_with( $path, 'guides/' ) ) {
			$slug = substr( $path, 7 );
			if ( '' !== $slug && false === strpos( $slug, '/' ) ) {
				$target = $map[ $slug ] ?? '/' . $slug . '/';
				wp_safe_redirect( home_url( $target ), 301 );
				exit;
			}
		}
	},
	1
);
