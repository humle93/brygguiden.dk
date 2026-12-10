<?php
/**
 * Brygguiden – barne-tema til GeneratePress (mappe: kaffeguiden).
 *
 * Fase 3: farver og typografi ligger i style.css, og de genbrugelige blokke
 * (affiliate-linje, produktboks, »Du skal bruge« og annonceplads) registreres
 * som blokmønstre.
 * Fase 5: footer-linjen med Om · Sådan tester vi · Affiliate · Privatliv og
 * cookies · Kontakt · © Brygguiden.
 *
 * @package Kaffeguiden
 */

defined( 'ABSPATH' ) || exit;

/**
 * GeneratePress enqueuer selv barne-temaets style.css som «generate-child»,
 * så temaet skal ikke enqueue det igen.
 */

/**
 * Blokmønstre til de genbrugelige blokke i planen, fase 3 punkt 5.
 */
add_action(
	'init',
	function () {
		if ( ! function_exists( 'register_block_pattern' ) ) {
			return;
		}

		if ( function_exists( 'register_block_pattern_category' ) ) {
			register_block_pattern_category(
				'kaffeguiden',
				array( 'label' => __( 'Kaffeguiden', 'kaffeguiden' ) )
			);
		}

		$affiliate = <<<'HTML'
<!-- wp:group {"className":"kg-affiliate-linje"} -->
<div class="wp-block-group kg-affiliate-linje"><!-- wp:paragraph -->
<p>Siden indeholder affiliate-links. Køber du via dem, får vi en lille provision. Det koster ikke dig noget ekstra.</p>
<!-- /wp:paragraph --></div>
<!-- /wp:group -->
HTML;

		$produktboks = <<<'HTML'
<!-- wp:group {"className":"kg-produktboks","layout":{"type":"constrained"}} -->
<div class="wp-block-group kg-produktboks"><!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Produktnavn</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Kort begrundelse for, hvorfor produktet er med.</p>
<!-- /wp:paragraph -->

<!-- wp:columns -->
<div class="wp-block-columns"><!-- wp:column -->
<div class="wp-block-column"><!-- wp:heading {"level":4} -->
<h4 class="wp-block-heading">Fordele</h4>
<!-- /wp:heading -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Fordel</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list --></div>
<!-- /wp:column -->

<!-- wp:column -->
<div class="wp-block-column"><!-- wp:heading {"level":4} -->
<h4 class="wp-block-heading">Ulemper</h4>
<!-- /wp:heading -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Ulempe</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list --></div>
<!-- /wp:column --></div>
<!-- /wp:columns -->

<!-- wp:buttons -->
<div class="wp-block-buttons"><!-- wp:button -->
<div class="wp-block-button"><a class="wp-block-button__link wp-element-button" href="#">Se dagspris hos forhandler (Reklamelink)</a></div>
<!-- /wp:button --></div>
<!-- /wp:buttons --></div>
<!-- /wp:group -->
HTML;

		$skal_bruge = <<<'HTML'
<!-- wp:group {"className":"kg-skal-bruge","layout":{"type":"constrained"}} -->
<div class="wp-block-group kg-skal-bruge"><!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Du skal bruge</h3>
<!-- /wp:heading -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Redskab</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Råvare</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list --></div>
<!-- /wp:group -->
HTML;

		$annonceplads = <<<'HTML'
<!-- wp:group {"className":"kg-annonceplads","layout":{"type":"constrained"}} -->
<div class="wp-block-group kg-annonceplads"><!-- wp:paragraph {"align":"center"} -->
<p class="has-text-align-center">Annonceplads</p>
<!-- /wp:paragraph --></div>
<!-- /wp:group -->
HTML;

		register_block_pattern(
			'kaffeguiden/affiliate-linje',
			array(
				'title'       => __( 'Affiliate-linje', 'kaffeguiden' ),
				'description' => __( 'Fast linje om affiliate-links, fx under en guide.', 'kaffeguiden' ),
				'categories'  => array( 'kaffeguiden' ),
				'content'     => $affiliate,
			)
		);

		register_block_pattern(
			'kaffeguiden/produktboks',
			array(
				'title'       => __( 'Produktboks', 'kaffeguiden' ),
				'description' => __( 'Navn, kort begrundelse, fordele og ulemper samt knap til butikken.', 'kaffeguiden' ),
				'categories'  => array( 'kaffeguiden' ),
				'content'     => $produktboks,
			)
		);

		register_block_pattern(
			'kaffeguiden/du-skal-bruge',
			array(
				'title'       => __( 'Du skal bruge', 'kaffeguiden' ),
				'description' => __( 'Boks til guide-sider med udstyr og råvarer.', 'kaffeguiden' ),
				'categories'  => array( 'kaffeguiden' ),
				'content'     => $skal_bruge,
			)
		);

		register_block_pattern(
			'kaffeguiden/annonceplads',
			array(
				'title'       => __( 'Annonceplads', 'kaffeguiden' ),
				'description' => __( 'Tom blok med fast højde, klar til AdSense.', 'kaffeguiden' ),
				'categories'  => array( 'kaffeguiden' ),
				'content'     => $annonceplads,
			)
		);
	}
);

/**
 * Footer-linjen fra fase 5. Sider, der endnu ikke findes, vises som tekst uden link.
 */
add_filter(
	'generate_copyright',
	function ( $copy ) {
		$sider = array(
			'om-brygguiden'        => __( 'Om', 'kaffeguiden' ),
			'saadan-tester-vi'     => __( 'Sådan tester vi', 'kaffeguiden' ),
			'affiliate-og-reklame' => __( 'Affiliate', 'kaffeguiden' ),
			'privatliv-og-cookies' => __( 'Privatliv og cookies', 'kaffeguiden' ),
			'kontakt'              => __( 'Kontakt', 'kaffeguiden' ),
		);

		$dele = array();

		foreach ( $sider as $slug => $tekst ) {
			$side = get_page_by_path( $slug );

			if ( $side ) {
				$dele[] = '<a href="' . esc_url( get_permalink( $side ) ) . '">' . esc_html( $tekst ) . '</a>';
			} else {
				$dele[] = '<span>' . esc_html( $tekst ) . '</span>';
			}
		}

		$dele[] = '&copy; Brygguiden ' . gmdate( 'Y' );

		return implode( ' &middot; ', $dele );
	}
);

/**
 * Korte guide-URL'er: /cold-brew/ i stedet for /guides/cold-brew/.
 *
 * Siderne beholder Guides som forælder i admin og i menuen, men planens
 * links (og forsiden) bruger de korte adresser.
 */
function kg_guide_boern() {
	static $boern = null;

	if ( null !== $boern ) {
		return $boern;
	}

	$boern  = array();
	$guides = get_page_by_path( 'guides' );

	if ( $guides ) {
		$boern = get_posts(
			array(
				'post_type'      => 'page',
				'post_status'    => 'publish',
				'post_parent'    => $guides->ID,
				'posts_per_page' => -1,
				'orderby'        => 'menu_order title',
				'order'          => 'ASC',
			)
		);
	}

	return $boern;
}

add_filter(
	'page_link',
	function ( $link, $post_id ) {
		$post = get_post( $post_id );

		if ( ! $post || 'page' !== $post->post_type ) {
			return $link;
		}

		foreach ( kg_guide_boern() as $barn ) {
			if ( (int) $barn->ID === (int) $post->ID ) {
				return home_url( '/' . $barn->post_name . '/' );
			}
		}

		return $link;
	},
	10,
	2
);

add_action(
	'init',
	function () {
		foreach ( kg_guide_boern() as $barn ) {
			add_rewrite_rule(
				'^' . preg_quote( $barn->post_name, '/' ) . '/?$',
				'index.php?page_id=' . (int) $barn->ID,
				'top'
			);
		}
	}
);

/**
 * Roadmap 1.6 – én dato: »Opdateret: …« hvis siden er ændret, ellers »Publiceret: …«.
 */
add_filter(
	'generate_post_date_output',
	function ( $output ) {
		if ( get_the_time( 'U' ) === get_the_modified_time( 'U' ) ) {
			return sprintf(
				'<span class="posted-on"><time class="entry-date published" datetime="%1$s" itemprop="datePublished">Publiceret: %2$s</time></span> ',
				esc_attr( get_the_date( 'c' ) ),
				esc_html( get_the_date() )
			);
		}

		return sprintf(
			'<span class="posted-on"><time class="entry-date bg-updated" datetime="%1$s" itemprop="dateModified">Opdateret: %2$s</time></span> ',
			esc_attr( get_the_modified_date( 'c' ) ),
			esc_html( get_the_modified_date() )
		);
	},
	20
);

/**
 * Roadmap 1.6 – kort forfatterboks efter indholdet på indlæg (E-E-A-T).
 */
add_action(
	'generate_after_entry_content',
	function () {
		if ( ! is_singular( 'post' ) ) {
			return;
		}

		$om     = get_page_by_path( 'om-brygguiden' );
		$tester = get_page_by_path( 'saadan-tester-vi' );

		printf(
			'<aside class="bg-brew-box bg-author-box" aria-label="%1$s"><p><strong>%2$s</strong></p><p>%3$s</p><p><a href="%4$s">Om redaktionen</a> · <a href="%5$s">Sådan tester vi</a></p></aside>',
			esc_attr__( 'Om forfatteren', 'kaffeguiden' ),
			esc_html( get_the_author() ),
			esc_html__( 'Brygguiden er en uafhængig dansk guideside om kaffegrej og kaffebrygning derhjemme. Guiderne bygger på praktisk brug, producenternes dokumentation og anerkendte bryggeprincipper – ikke på betalte placeringer.', 'kaffeguiden' ),
			esc_url( $om ? get_permalink( $om ) : home_url( '/om-brygguiden/' ) ),
			esc_url( $tester ? get_permalink( $tester ) : home_url( '/saadan-tester-vi/' ) )
		);
	},
	10
);

/**
 * Roadmap 2.5 – FAQ-blokmønster (spørgsmål som h3 + svar), så FAQ-schema kan genereres.
 */
add_action(
	'init',
	function () {
		if ( ! function_exists( 'register_block_pattern' ) ) {
			return;
		}

		register_block_pattern(
			'kaffeguiden/faq',
			array(
				'title'       => __( 'FAQ – Ofte stillede spørgsmål', 'kaffeguiden' ),
				'description' => __( 'FAQ-sektion med spørgsmål som h3 og svar som afsnit.', 'kaffeguiden' ),
				'categories'  => array( 'kaffeguiden' ),
				'content'     => "<!-- wp:heading -->\n<h2 class=\"wp-block-heading\">Ofte stillede spørgsmål</h2>\n<!-- /wp:heading -->\n\n<!-- wp:heading {\"level\":3} -->\n<h3 class=\"wp-block-heading\">Spørgsmål?</h3>\n<!-- /wp:heading -->\n\n<!-- wp:paragraph -->\n<p>Kort, konkret svar.</p>\n<!-- /wp:paragraph -->\n\n<!-- wp:heading {\"level\":3} -->\n<h3 class=\"wp-block-heading\">Spørgsmål?</h3>\n<!-- /wp:heading -->\n\n<!-- wp:paragraph -->\n<p>Kort, konkret svar.</p>\n<!-- /wp:paragraph -->",
			)
		);
	},
	20
);

/**
 * Roadmap 4.4 – ingen døde interne links: links til sider, der endnu ikke er
 * udgivet (kladder), vises som almindelig tekst, indtil siden udgives.
 * Linket kommer automatisk tilbage, så snart målsiden er publiceret.
 */
add_filter(
	'the_content',
	function ( $content ) {
		if ( is_admin() || false === strpos( $content, '<a ' ) ) {
			return $content;
		}

		static $live_cache = array();
		$home              = untrailingslashit( home_url() );

		return preg_replace_callback(
			'#<a\s[^>]*href="(?:' . preg_quote( $home, '#' ) . ')?/([a-z0-9-]+)/"[^>]*>(.*?)</a>#is',
			function ( $m ) use ( &$live_cache ) {
				$slug = $m[1];
				if ( in_array( $slug, array( 'go', 'wp-admin', 'feed' ), true ) ) {
					return $m[0];
				}
				if ( ! array_key_exists( $slug, $live_cache ) ) {
					$post = get_page_by_path( $slug, OBJECT, array( 'post', 'page' ) );
					if ( $post && 'publish' === $post->post_status ) {
						$live_cache[ $slug ] = true;
					} elseif ( ! $post && url_to_postid( home_url( '/' . $slug . '/' ) ) ) {
						$live_cache[ $slug ] = true;
					} elseif ( ! $post && ( term_exists( $slug, 'category' ) || term_exists( $slug, 'post_tag' ) ) ) {
						$live_cache[ $slug ] = true;
					} else {
						$live_cache[ $slug ] = false;
					}
				}
				return $live_cache[ $slug ] ? $m[0] : $m[2];
			},
			$content
		);
	},
	20
);

/**
 * Forfatter-URL er ændret fra /author/humle91/ til /author/redaktionen/ (roadmap 1.6).
 * Redirection-pluginet er ikke sat op, så 301 ligger her.
 */
add_action(
	'template_redirect',
	function () {
		$path = isset( $_SERVER['REQUEST_URI'] ) ? (string) wp_parse_url( wp_unslash( $_SERVER['REQUEST_URI'] ), PHP_URL_PATH ) : '';
		if ( preg_match( '#^/author/humle91(/.*)?$#i', $path, $m ) ) {
			wp_safe_redirect( home_url( '/author/redaktionen' . ( $m[1] ?? '/' ) ), 301 );
			exit;
		}
	},
	1
);

/* =========================================================
 * 14. YDELSE (30. nov. 2026)
 * Emoji-scripts, jQuery Migrate og sprogskifter-assets fjernes,
 * scripts defer'es, logoet indlæses med det samme (LCP).
 * ========================================================= */
add_action( 'init', function () {
	remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
	remove_action( 'wp_enqueue_scripts', 'wp_enqueue_emoji_styles' );
	remove_action( 'wp_print_styles', 'print_emoji_styles' );
	remove_filter( 'the_content_feed', 'wp_staticize_emoji' );
	remove_filter( 'comment_text_rss', 'wp_staticize_emoji' );
	remove_filter( 'wp_mail', 'wp_staticize_emoji_for_email' );
	add_filter( 'emoji_svg_url', '__return_false' );
} );

add_action( 'wp_default_scripts', function ( $scripts ) {
	if ( is_admin() || empty( $scripts->registered['jquery'] ) ) {
		return;
	}
	$scripts->registered['jquery']->deps = array_diff( $scripts->registered['jquery']->deps, array( 'jquery-migrate' ) );
} );

add_action( 'wp_enqueue_scripts', function () {
	// Sitet har kun dansk – sprogskifteren fra TranslatePress er skjult og unødvendig.
	wp_dequeue_script( 'trp-language-switcher-js-v2' );
	wp_dequeue_style( 'trp-language-switcher-v2' );
	foreach ( array( 'jquery-core', 'jquery', 'ta_main_js', 'generate-menu' ) as $handle ) {
		if ( wp_script_is( $handle, 'registered' ) ) {
			wp_script_add_data( $handle, 'strategy', 'defer' );
		}
	}
}, 999 );

add_filter( 'generate_logo_attributes', function ( $attr ) {
	$attr['width']         = '320';
	$attr['height']        = '72';
	$attr['fetchpriority'] = 'high';
	$attr['decoding']      = 'async';
	return $attr;
} );

add_filter( 'w3tc_lazyload_excludes', function ( $excludes ) {
	$excludes   = (array) $excludes;
	$excludes[] = 'is-logo-image';
	return $excludes;
} );

add_filter( 'wp_revisions_to_keep', function () {
	return 10;
} );
