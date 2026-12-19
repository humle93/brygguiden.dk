<?php
/**
 * Brygguiden – GeneratePress child-tema (functions.php)
 *
 * Lukker disse roadmap-punkter, når filen er rullet ud i child-temaet
 * (eller indsat via Code Snippets → "Kør overalt"):
 *   1.4  Kontakt-link i footeren som femte tillidslink
 *   1.5  Brandnavnet Brygguiden i footeren (ikke "Kaffeguiden")
 *   1.6  Forfatter = Brygguiden Redaktionen + kun ÉN dato ("Opdateret: …")
 *
 * Selve site-titlen, logoet og menupunkt-titlerne rettes via
 * tools/brygguiden_fix.py (REST) eller manuelt i WordPress – se docs/DEPLOY-PLAN.md.
 *
 * Idempotent: gentagne kald ændrer intet.
 */

defined( 'ABSPATH' ) || exit;

if ( ! defined( 'BG_BRAND' ) ) {
	define( 'BG_BRAND', 'Brygguiden' );
}
if ( ! defined( 'BG_EDITOR_NAME' ) ) {
	define( 'BG_EDITOR_NAME', 'Brygguiden Redaktionen' );
}
if ( ! defined( 'BG_CONTACT_PATH' ) ) {
	define( 'BG_CONTACT_PATH', '/kontakt/' );
}

/* ---------------------------------------------------------------------------
 * 1.6 – Forfatternavn: vis redaktionen, ikke brugernavnet "Humle91"
 * ------------------------------------------------------------------------- */

/**
 * Oversætter det gamle brugernavn til redaktionens visningsnavn.
 *
 * @param string $name Visningsnavn.
 * @return string
 */
function bg_editorial_author_name( $name ) {
	$legacy = array( 'humle91', 'humle93' );

	if ( '' === trim( (string) $name ) ) {
		return BG_EDITOR_NAME;
	}

	if ( in_array( strtolower( trim( (string) $name ) ), $legacy, true ) ) {
		return BG_EDITOR_NAME;
	}

	return $name;
}
add_filter( 'the_author', 'bg_editorial_author_name', 10, 1 );
add_filter( 'get_the_author_display_name', 'bg_editorial_author_name', 10, 1 );

/**
 * Kort forfatterboks efter indholdet på indlæg (E-E-A-T).
 */
function bg_author_box() {
	if ( ! is_singular( 'post' ) ) {
		return;
	}

	printf(
		'<div class="bg-brew-box bg-author-box"><p><strong>%1$s</strong></p><p>%2$s</p><p><a href="%3$s">Læs mere om redaktionen</a> · <a href="%4$s">Sådan tester vi</a></p></div>',
		esc_html( BG_EDITOR_NAME ),
		esc_html__( 'Vi brygger kaffe hver dag og tester grejet i eget køkken. Guiderne bygger på egne erfaringer og på producenternes dokumentation – ikke på betalte placeringer.', 'brygguiden' ),
		esc_url( home_url( '/om-brygguiden/' ) ),
		esc_url( home_url( '/saadan-tester-vi/' ) )
	);
}
add_action( 'generate_after_entry_content', 'bg_author_box', 10 );

/* ---------------------------------------------------------------------------
 * 1.6 – Én dato: "Publiceret" eller "Opdateret", aldrig begge
 * ------------------------------------------------------------------------- */

/**
 * Erstatter temaets dobbelte datovisning med ét tydeligt format.
 *
 * @param string $output      Ubrugt; GeneratePress' HTML erstattes helt.
 * @param string $time_string Ubrugt; bevares for filter-signaturen.
 * @return string
 */
function bg_single_updated_date( $output, $time_string = '' ) {
	unset( $output, $time_string );

	if ( get_the_time( 'U' ) === get_the_modified_time( 'U' ) ) {
		return sprintf(
			'<span class="posted-on"><time class="entry-date published" datetime="%1$s" itemprop="datePublished">Publiceret: %2$s</time></span> ',
			esc_attr( get_the_date( 'c' ) ),
			esc_html( get_the_date() )
		);
	}

	return sprintf(
		'<span class="posted-on"><time class="updated" datetime="%1$s" itemprop="dateModified">Opdateret: %2$s</time></span> ',
		esc_attr( get_the_modified_date( 'c' ) ),
		esc_html( get_the_modified_date() )
	);
}
add_filter( 'generate_post_date_output', 'bg_single_updated_date', 10, 2 );

/* ---------------------------------------------------------------------------
 * 1.4 + 1.5 – Footer: Kontakt-link som femte tillidslink og korrekt brand
 * ------------------------------------------------------------------------- */

/**
 * Tilføjer Kontakt som sidste punkt i footer-menuen, hvis det mangler.
 *
 * @param string   $items Menu-HTML.
 * @param stdClass $args  Menu-argumenter.
 * @return string
 */
function bg_footer_contact_link( $items, $args ) {
	if ( empty( $args->theme_location ) || 'footer' !== $args->theme_location ) {
		return $items;
	}

	if ( false !== strpos( $items, BG_CONTACT_PATH ) ) {
		return $items;
	}

	$items .= sprintf(
		'<li class="menu-item bg-menu-contact"><a href="%1$s">Kontakt</a></li>',
		esc_url( home_url( BG_CONTACT_PATH ) )
	);

	return $items;
}
add_filter( 'wp_nav_menu_items', 'bg_footer_contact_link', 10, 2 );

/**
 * Retter brandnavnet i copyright-linjen og sikrer Kontakt-linket dér,
 * hvis footeren bruger copyright-tekst i stedet for en menu.
 *
 * @param string $output Copyright-HTML.
 * @return string
 */
function bg_footer_brand_and_contact( $output ) {
	$output = str_replace( array( 'Kaffeguiden', 'kaffeguiden' ), array( BG_BRAND, 'brygguiden' ), $output );

	if ( false === strpos( $output, BG_CONTACT_PATH ) ) {
		$output .= sprintf(
			' · <a href="%1$s">Kontakt</a>',
			esc_url( home_url( BG_CONTACT_PATH ) )
		);
	}

	return $output;
}
add_filter( 'generate_copyright', 'bg_footer_brand_and_contact', 10, 1 );

/**
 * Retter brandnavnet i affiliate-linjen øverst ("Kaffeguiden kan modtage
 * provision ..."). Erstatter kun den præcise sætning, ikke URL'er, så
 * sociale links ikke brydes. Social-URL'er rettes separat, når de rigtige
 * Brygguiden-konti er bekræftet.
 */
function bg_fix_affiliate_bar_brand() {
	if ( is_admin() || wp_doing_ajax() || wp_is_json_request() ) {
		return;
	}
	ob_start(
		static function ( $html ) {
			return str_replace( 'Kaffeguiden kan modtage provision', 'Brygguiden kan modtage provision', $html );
		}
	);
}
add_action( 'template_redirect', 'bg_fix_affiliate_bar_brand', 1 );
