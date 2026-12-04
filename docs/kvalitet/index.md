# Kvalitet og gjennomgang

<p class="ingress">Test, verifiser og gå gjennom det agenten har laget. Kravene er de samme som uten KI: tester som kan kjøres lokalt, og gjennomgang av minst én annen på teamet før merge (ADR0035).</p>

## Guidene

| Guide | Merke | Hva den handler om |
|---|---|---|
| [Test og verifiser det agenten lager](https://ki-praksis.intern.ssb.no/praksis/verifiser-og-test) | <span class="status kp">Fra ki-praksis</span> | Be om tester som sjekker forretningsreglene, ikke koden, og kjør samme sjekker som CI. |
| [Gå gjennom kode fra en agent](https://ki-praksis.intern.ssb.no/praksis/gjennomga-ki-kode) | <span class="status kp">Fra ki-praksis</span> | Hva du ser etter før du godkjenner en endring en agent har laget. |

<small>Titler og beskrivelser er hentet fra guidene i ki-praksis (desember 2026). Lenkene virker bare på SSBs interne nett.</small>

## For statistikk

Kode som produserer statistikk kan være feil uten å feile. *Test og verifiser* sier at testene skal sjekke forretningsreglene, ikke koden. For statistikk betyr det i tillegg å sammenligne totaler og fordelinger før og etter en endring. Det står i [utkastet for statistikere](../statistikere/utkast.md#kontroll-av-tall), og kan bli et tillegg her når statistikersporet får en plass.
