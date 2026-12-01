=== Brygguiden Bridge ===
Contributors: brygguiden
Requires at least: 6.0
Requires PHP: 7.4
Stable tag: 0.1.0
License: GPLv2 or later

Sikker bro mellem Command Center og WordPress.

== Hvad den gör ==

* Én signeret REST-flade: /wp-json/brygguiden/v1/jobs
* Idempotente jobs: samme job-id + samme body køres kun én gang
* Tilladelsesrapport: versioner, capabilities, plugins, permalinks, ads.txt
* Installation af allowlistede plugins (Rank Math, Complianz, Site Kit)
* Idempotente indstillinger: permalinks, pt_post_sitemap, sitemap-cache
* ads.txt skrives kun i google-format
* Kladde-import der aldrig rörer en publiceret side — live-sider lægges i karantæne
* Publicering kræver en separat, signeret godkendelse

== Installation ==

1. Kopiér mappen til wp-content/mu-plugins/brygguiden-bridge/ (SFTP eller SSH).
   MU-plugins aktiveres automatisk, men skal installeres förste gang med
   administrationsadgang — et plugin kan ikke give sig selv rettigheder.
2. Læg hemmeligheden i wp-config.php, over "/* That's all, stop editing! */":

   define('BRIDGE_SECRET', 'et-langt-tilfaeldigt-ord');

3. Ryd permalinks: Indstillinger -> Permalinks -> Gem (eller kör ensure_options).
4. Bevis forbindelsen med klienten:

   BRIDGE_SECRET=... BRIDGE_URL=https://brygguiden.dk/wp-json/brygguiden/v1 \
     python3 tools/bridge_client.py check_permissions

== Heads-up ==

* Broen har ingen vilkårlig PHP-eksekvering. Kun handlingerne i class-actions.php.
* BRIDGE_SECRET m\303\245 ikke i git. Den ligger i wp-config.php og i milj\303\270et, ikke i databasen.
* Applikationsadgangskoden (Brugere -> Profil) skal tilh\303\270re en bruger med
  edit_posts, manage_options og install_plugins for de handlinger, der kr\303\246ver det.
