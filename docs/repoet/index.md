# Gjør repoet klart for agenter

<p class="ingress">Uten instruksjoner i repoet starter hver agent uten å kjenne prosjektet. Med en <code>AGENTS.md</code> og noen få filer ved siden av får alle agenter samme kontekst og samme grenser, uansett hvilken klient utvikleren bruker.</p>

## Guidene

| Guide | Merke | Hva den handler om |
|---|---|---|
| [Gjør repoet klart for agenter](https://ki-praksis.intern.ssb.no/praksis/forbered-repoet) | <span class="status endres">Endres</span> | Hva du bør ha på plass før agenter skal jobbe i repoet, med eksempelfiler du kan ta utgangspunkt i. **Forslag:** ADR0039 vises som foreslått. |
| [Filer agentene leser](https://ki-praksis.intern.ssb.no/praksis/filer-agentene-leser) | <span class="status endres">Endres</span> | AGENTS.md, instruksjoner, promptfiler og skills – hva de er, hvem som leser dem, og når du bruker hvilken. **Forslag:** «Påkrevd i SSB» blir «foreslått krav (ADR0039)». |
| [Skriv en god AGENTS.md](https://ki-praksis.intern.ssb.no/praksis/skriv-agents-md) | <span class="status endres">Endres</span> | Felles instruksjonsfil, så alle agenter i repoet får samme kontekst og regler. **Forslag:** ADR0039 vises som foreslått. |
| [Lag instruksjonsfiler](https://ki-praksis.intern.ssb.no/praksis/lag-instruksjonsfiler) | <span class="status kp">Fra ki-praksis</span> | Regler som gjelder bestemte filer, for eksempel testfiler, SQL eller notatbøker. |
| [Lag promptfiler](https://ki-praksis.intern.ssb.no/praksis/lag-promptfiler) | <span class="status kp">Fra ki-praksis</span> | Gjenbrukbare oppgaver teamet starter med /navn i Copilot Chat. |
| [Lag skills](https://ki-praksis.intern.ssb.no/praksis/lag-skills) | <span class="status endres">Endres</span> | Oppskrifter agenten henter selv når oppgaven passer, gjerne med maler og skript. **Forslag:** Lenke til ny guide om [felles skills](../repoet/felles-skills.md). |
| [Bruk felles skills](felles-skills.md) | <span class="status nytt">Nytt</span> | Skills fra SSBs felles bibliotek: hva de er, hvordan du installerer dem, og hvordan de skiller seg fra eksemplene i github-copilot. |
| [Lag egne agenter](https://ki-praksis.intern.ssb.no/praksis/lag-agenter) | <span class="status kp">Fra ki-praksis</span> | En agent med fast rolle, for eksempel en testskriver eller en reviewer for teamets repo. |
| [Beskytt repoet før agentene slippes til](https://ki-praksis.intern.ssb.no/praksis/beskytt-repoet) | <span class="status endres">Endres</span> | Det som aldri skal skje, må stoppes i GitHub, ikke bare stå i en instruksjonsfil. **Forslag:** ADR0039 vises som foreslått. |

<small>Titler og beskrivelser er hentet fra guidene i ki-praksis (desember 2026). Lenkene virker bare på SSBs interne nett.</small>

## To måter å dele på

<figure class="figur" id="figur-4" markdown="span">
  [![To måter å dele på. Kopier og tilpass fra github-copilot, eller installer og oppdater fra ssb-agent-skills](../figurer/4-katalog.svg){ loading=lazy }](../figurer/4-katalog.svg)
  <figcaption>Figur 4. To måter å dele på · <a href="../figurer/4-katalog.svg" download>Last ned SVG</a></figcaption>
</figure>

SSB har nå to felles steder for filer som tilpasser agentene, og de deler på hver sin måte:

| | github-copilot | ssb-agent-skills |
|---|---|---|
| **Hva** | Retningslinjer, mal for `AGENTS.md`, eksempler på promptfiler og generelle skills | Skills med SSB-kunnskap for statistikkproduksjon, foreløpig `ssb-klass` |
| **Hvordan** | Du kopierer og tilpasser | Du installerer med `gh skill install` og oppdaterer med `gh skill update` |
| **Hvem eier kopien** | Teamet | Biblioteket, så lenge du ikke endrer den |
| **Forbedringer** | Rulles ikke ut automatisk (sagt i ADR0039) | Hentes med én kommando |
| **Eier av kilden** | Tech Lead Forum (ADR0039) | <span class="status avklares">Avklares</span> |
| **Grunnlag** | ADR0039, foreslått | Ingen ADR |

Begge kan være riktige. Men noen må si hva som deles hvordan. Se [Bruk felles skills](felles-skills.md).
