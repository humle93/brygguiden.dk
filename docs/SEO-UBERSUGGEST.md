# Brygguiden – ændringer efter Ubersuggest

De 19 titler i `deploy/seo-brygguiden.json` gælder WordPress. 12 har også en
kladde med samme slug. Brug aldrig det statiske sites omdirigeringer som
kilde til WordPress. Bevar adresserne for espressokværn, kaffebønner og
mælkeskummer-kande. De er læsbare og har selvrefererende canonical.

Kør fra WordPress-roden på værten med WP-CLI og Rank Math. Sæt REPO til
den absolutte sti til projektet. Første kommando viser kun forskellene.
Gennemgå dem inden skrivning. Gem backup uden for webroden.

```sh
python3 "$REPO/tools/seo_titles.py"
python3 "$REPO/tools/seo_titles.py" --apply "$HOME/brygguiden-$(date +%s).json"
```

Scriptet stopper før skrivning ved en tvetydig adresse. Ved fejl undervejs
kan nogle titler være ændret. Kontrollér backup og de berørte værdier.
Gendan pr. id med `wp post meta update ID rank_math_title 'tidligere værdi'`
eller `wp post meta delete ID rank_math_title` ved tom liste i before.
Ryd sidecache og sammenhold HTML-titler med planen. Kontrollér at en ny
tørkørsel viser en tom liste.

De 21 artikler i review_noindex er kun til redaktionel gennemgang.
De er under projektets grænse på 800 ord. Undersøg især overlap mellem
bitter-kaffe og hvorfor-smager-kaffe-sur-eller-bitter samt vand-til-kaffe
og vandhaardhed-og-kaffe. Saml overlappende svar på den stærkeste side.
Udbyg særskilte artikler i kladdeform med konkrete vejledninger, før
redaktionen godkender indeksering og kontrollerer sitemap og canonical.
Bevar /go/ uændret.

Overfør det nye afsnit om valg til én kop fra maelkeskummer.html til
en redaktionel kladde uden at overskrive den udgivne version. Kontrollér
overskrift og beskrivelse efter godkendelse. Følg klik og placeringer for
“lille mælkeskummer” og “mælkeskummer håndholdt” over 28 dage.
