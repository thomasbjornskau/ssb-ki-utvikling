# Verktøy og datanivå

<p class="ingress">Verktøysiden i ki-praksis sier hvilke verktøy som er tillatt. Den sier ikke hvilke data du kan bruke dem med, og den har ingen plass for verktøyene statistikerne bruker. Begge deler kan legges til uten å røre reglene.</p>

<span class="status endres">Endres</span> Gjelder `/verktoy` og `content/data/verktoy.json` i ki-praksis.

## Verktøyene i dag

Fra `verktoy.json`, oppdatert 11.11.2026. Kilde for alle: [ADR0038](https://github.com/statisticsnorway/adr/blob/main/docs/0038-bruk-av-agentiske-kodeverktøy-i-applikasjonsutvikling.md), som velger GitHub Copilot Business og nevner VS Code, GitHub, OpenCode og Zed.

| Verktøy | Type | Status | Merknad |
|---|---|---|---|
| VS Code | Editor | <span class="status finnes">Tillatt</span> | Copilot Chat og agentmodus |
| OpenCode | Terminal | <span class="status finnes">Tillatt</span> | Agent i terminalen, med Copilot-lisensen |
| Zed | Editor | <span class="status finnes">Tillatt</span> | Innebygd agent, med Copilot-lisensen |
| GitHub.com | Web | <span class="status finnes">Tillatt</span> | Copilot Chat og code review. Coding agent er ikke tillatt før tech leads har avklart det |
| IntelliJ / JetBrains | Editor | <span class="status avklares">Avklares</span> | Ikke nevnt i ADR0038. Tech leads avgjør |
| Copilot CLI | Terminal | <span class="status avklares">Avklares</span> | Ikke nevnt i ADR0038. Tech leads avgjør |

## Ikke tillatt

| Hva | Kilde |
|---|---|
| Private abonnement og modeller utenom de sentralt administrerte lisensene | [ADR0035](https://github.com/statisticsnorway/adr/blob/main/docs/0035-retningslinjer-for-sikker-koding.md) |
| Agenter som arbeider på egen hånd uten at du godkjenner hver handling | [ADR0035](https://github.com/statisticsnorway/adr/blob/main/docs/0035-retningslinjer-for-sikker-koding.md) |

Dette står allerede i *Regler for KI-verktøy* og *Zed, GitHub.com og klienter som avklares*. <span class="status endres">Endres</span> Forslag: verktøysiden lenker dit, så det som ikke er lov, synes der folk ser etter verktøy.

## Forslag 1: datanivå

Legg til hvilke data verktøyene kan brukes med. Samme svar gjelder alle tillatte verktøy, så det kan stå én gang over tabellen:

| Datanivå | Eksempler | Tillatte verktøy | Kilde |
|---|---|---|---|
| **Åpent** | Publisert statistikk, åpen kode, offentlige dokumenter | Ja | <span class="status nytt">Forslag</span> |
| **Internt** | Kode i interne repoer uten data, dokumentasjon, metadata | Ja, uten interne URL-er og hemmeligheter | <span class="status nytt">Forslag</span>, delvis retningslinjene punkt 6 |
| **Taushetsbelagt** | Mikrodata, personopplysninger, ekte datasett | Nei | Retningslinjene punkt 5–6, *data-og-personvern* |
| **Upubliserte tall** | Tabeller og aggregater før publisering | Nei | <span class="status nytt">Forslag</span>, se [Data og taushetsplikt](../regler/data.md) |

Det viktigste nivået, taushetsbelagte data, har altså kilde. Inndelingen i åpent og internt er ny, men bekrefter bare det som allerede gjelder.

## Forslag 2: verktøy som venter

Statistikere skriver kode i Dapla Lab, ofte i JupyterLab, RStudio eller Positron. ADR0038 definerer utviklere som kodere på ekspertteam med en tech lead, som utvikler applikasjoner lokalt. Andre som mener de trenger lisens, skal kontakte leveranseansvarlig: seksjonslederen i S724, seksjon for dataplattform. Verktøyene bør stå på verktøysiden likevel, med en egen status, så det synes at spørsmålet er kjent:

| Verktøy | Type | Status | Merknad |
|---|---|---|---|
| JupyterLab i Dapla Lab | Notebook | <span class="status venter">Venter</span> | Lisens via S724 |
| RStudio / Positron i Dapla Lab | Editor | <span class="status venter">Venter</span> | Lisens via S724 |
| VS Code i Dapla Lab | Editor | <span class="status venter">Venter</span> | Er det samme vurdering som lokalt? |
| OpenCode i Dapla Lab | Terminal | <span class="status venter">Venter</span> | ssb-agent-skills installerer skills for OpenCode, til repoer for statistikkproduksjon |

Dette krever en tredje status, `venter`, i skjemaet i `src/lib/data.ts`. I dag tillater det bare `tillatt` og `avklares`.

## Hvorfor dette er det vanskelige spørsmålet

For utviklere ligger dataene et annet sted enn koden. For statistikere i Dapla ligger de i samme miljø, ofte i samme notebook. Et verktøy som er trygt på en utviklers maskin, er ikke nødvendigvis trygt der mikrodataene er. Derfor trenger det en egen vurdering, og derfor er figur 1 tydelig på at det er åpent. At ssb-agent-skills allerede retter seg mot OpenCode i statistikkproduksjonen, gjør vurderingen mer presserende.

Én ting til: ADR0038 vurderte Google Vertex AI og valgte den bort, blant annet fordi kostnadene er vanskeligere å styre. Dapla kjører på Google Cloud. Skal KI inn i Dapla, må det trolig vurderes for seg, ikke bare som en utvidelse av ADR0038.
