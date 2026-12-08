# Caching

Målt 8. dec. 2026 (W3TC 2.11.1, WP 7.1.5), read-only via Novamira og med `curl/8.5.0` (WAF'en svarer `HTTP 454` til browser-UA'er fra datacenter-IP'er).

**Page cache virker.** `file_generic` ("Disk: Enhanced"), lifetime 3600; primet fra sitemap med 55 URL'er (`post-sitemap.xml` 48, `page-sitemap.xml` 7), alle `200`; 55 filer `_index_*.html` i `wp-content/cache/page_enhanced/brygguiden.dk/`; varm TTFB 0,42-0,61 s.

**Objektcache bypasses.** Engine `redis` mod localhost:6379 uden adgangskode; footeren melder `0/301`, `0/286`, `0/288`; W3TC fornyer `w3tc-redis-bypass-<hash>` og `w3tc-redis-pending-<hash>` ved hver request (senest 8. dec. 2026 kl. 15:20 UTC), så cachen kun lever i den enkelte request. Simply.com giver først Redis på Pro/Enterprise.

**Beslutning: disk-engine.** `objectcache.engine` = `file` og markørfilerne slettes (enginen fra før 19. nov. 2026); kan rulles tilbage til `redis`. Ikke udført - afventer ejerens godkendelse i AI Activity.

**Kontrol.** `list-directory` på `page_enhanced` (`_index*.html`) = 55, og en URL med query-streng skal vise `Object Caching` over 0; footer-kommentaren ligger i den genererede HTML, så cachede sider viser et gammelt snapshot.
