# Data og taushetsplikt

<span class="status endres">Endres</span> Forslag til tillegg i guiden [Data, hemmeligheter og personvern](https://ki-praksis.intern.ssb.no/praksis/data-og-personvern), og i punkt 6 i [retningslinjene i github-copilot](https://github.com/statisticsnorway/github-copilot/blob/main/guidelines.md).

<p class="ingress">SSB får opplysninger om personer og foretak fordi vi lover å beskytte dem. Vi lover også at alle får tallene samtidig. Reglene for KI dekker det første godt. Det andre er ikke nevnt.</p>

## Det som allerede er dekket

Guiden i ki-praksis og retningslinjene i github-copilot sier sammen:

- Lim aldri inn mikrodata, fødselsnumre eller utdrag av ekte datasett i en prompt.
- Gi aldri agenten passord, tokens, nøkler, tilkoblingsstrenger eller interne URL-er.
- Pek aldri agenten mot produksjonsdata uten at et menneske har gått gjennom det først.
- Merk mapper med ekte data i en egen **Boundaries**-seksjon øverst i `AGENTS.md`.
- Skjerm filer med Content Exclusion på GitHub. (`.copilotignore` finnes ikke.)
- Det som aldri skal skje, håndheves i GitHub, ikke bare i en instruksjonsfil.

Eksempelet i github-copilot, `ssb-reiseliv`, viser hvordan dette ser ut i et statistikkrepo med fortrolige mikrodata om foretak. Det er et godt eksempel.

## Det som mangler: upubliserte tall

Et tall som ikke er publisert, er ofte et aggregat. Det sier ingenting om enkeltpersoner eller enkeltforetak, og faller derfor utenfor «personopplysninger» og «mikrodata». Likevel skal det ikke ut før publisering. Det er markedssensitivt, og vi har lovet lik tilgang.

En utvikler som feilsøker en tabellproduksjon, eller en statistiker som ber agenten forklare et avvik, kan lett lime inn et utdrag av en ferdig tabell før den er publisert. Ingen av reglene i dag sier at det er galt.

**Forslag til regel:** Før publisering er alle tall fortrolige, uansett aggregeringsnivå.

## Forslag til tekst

**I retningslinjene i github-copilot, punkt 6** (på engelsk, som resten av dokumentet):

> - Treat unpublished statistics as confidential, at every level of aggregation. Tables, totals and figures that have not yet been released must not be pasted into prompts or committed to the repo, even when they contain no personal data.

**I *Data, hemmeligheter og personvern*, under «Det du aldri skal gi til agenten»:**

> - Tall som ikke er publisert ennå, også når de er aggregerte og ikke inneholder personopplysninger. Før publisering er alle tall fortrolige.

## Hvem som bestemmer

Retningslinjene eies av Tech Lead Forum, som også eier ADR0039. Et tillegg der er en kortere vei enn en ny ADR. Om Tech Lead Forum mener regelen hører hjemme i en ADR, er ADR0039 det naturlige stedet, siden den ennå er et forslag.

## Hvis noe har gått galt

Har du limt inn noe du ikke skulle, si fra med det samme. Det er bedre å melde et avvik som viser seg å være ufarlig, enn å la være. <span class="status avklares">Avklares: lenke til avviksrutine</span>
