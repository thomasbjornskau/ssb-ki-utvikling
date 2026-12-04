# Bevisst bruk

<span class="status nytt">Nytt</span> Utkast til ny guide i ki-praksis, kategori `koding`, etter *Bruk mindre, få bedre svar*. Guiden har ingen ADR som kilde og merkes som forslag. To vedtak peker likevel samme vei: ADR0038 nevner behov for opplæring i riktig bruk, og ADR0035 krever at utvikleren skal vite hvilke kommandoer og hvilken kode som kjører.

<figure class="figur" id="figur-3" markdown="span">
  [![Grønn og rød sone i statistikkarbeid. Hvor KI sparer tid, og hvor forståelsen er verdien](../figurer/3-bevisst-bruk.svg){ loading=lazy }](../figurer/3-bevisst-bruk.svg)
  <figcaption>Figur 3. Grønn og rød sone i statistikkarbeid · <a href="../figurer/3-bevisst-bruk.svg" download>Last ned SVG</a></figcaption>
</figure>

<p class="ingress">Noen oppgaver er bare arbeid. Andre er arbeid som gjør deg flinkere. KI bør gjøre mye av det første og lite av det andre.</p>

## Skillet

**Grønn sone** er oppgaver der KI sparer tid uten at du mister noe du trenger. Du vet hva resultatet skal bli, og du ser raskt om det er riktig.

**Rød sone** er oppgaver der den tankemessige jobben er verdien. Det er her du bygger forståelsen av statistikken, dataene og koden. Lar du KI gjøre dette, får du et resultat, men ikke forståelsen.

Ideen er hentet fra Nav, som bruker den for utviklere. Vi har oversatt den til statistikkarbeid. *Styrker og fallgruver* i ki-praksis sier allerede at du må eie arkitektur, metode og riktighet selv. Denne guiden legger til hvorfor: det er der forståelsen bygges.

## Eksempler fra SSB

| Grønn sone | Rød sone |
|---|---|
| Skrive boilerplate og oppsett | Feilsøke et tall som ikke stemmer |
| Oversette syntaks fra SAS eller R | Avgjøre om en oversettelse gir samme resultat |
| Lage syntetiske testdata | Velge og begrunne metode |
| Skrive dokumentasjon for kode du forstår | Plausibilitetskontroll av nye tall |
| Formatere og rydde kode | Forstå en ny datakilde |
| Lage utkast til tester | Bestemme hva som skal testes |
| Forklare en feilmelding | Utforme kjernelogikk i produksjonsløpet |

Grensen er personlig. En erfaren statistiker kan ha mer i grønn sone enn en nyansatt. **Nyansatte bør ha flere oppgaver i rød sone**, nettopp fordi det er der de lærer.

## Tre vaner

### Prøv selv først

Før du ber KI om hjelp med en oppgave i rød sone, prøv selv. Nav bruker en regel om tre forsøk: tre ulike tilnærminger før du spør. Tallet er ikke viktig. Det viktige er at du har tenkt selv før du får et svar som former tankene dine.

### Generer, så forstå

Når du bruker KI-generert kode: spør hvorfor den er skrevet slik. Sjekk at du kan forklare hver del. Gjør bevisste endringer i stedet for å kopiere rett inn. Det tar litt lenger tid, og det er hele poenget.

### Legg merke til når du slutter å forstå

Det tydeligste varselet er når du tar i bruk noe du ikke kunne forklart. Det er ikke farlig én gang. Det er farlig som vane.

## Til ledere

Spør i medarbeidersamtaler og teammøter hva folk bruker KI til, og hva de gjør selv. Ikke som kontroll, men for å se om rød sone fortsatt får plass. Det er særlig viktig for nyansatte.
