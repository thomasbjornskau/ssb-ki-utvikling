# Regler og rammer

<p class="ingress">Det som gjelder for alle som bruker KI-verktøy i SSB. Reglene i ki-praksis har kilder, og kildene er bedre enn vi trodde i versjon 2.1. Ett hull står igjen, og én kilde er ennå bare et forslag.</p>

<figure class="figur" id="figur-1" markdown="span">
  [![Verktøy og datanivå. Verktøystatus med kilde, datanivåer der bare åpent og internt er forslag](../figurer/1-verktoy-og-datanivaa.svg){ loading=lazy }](../figurer/1-verktoy-og-datanivaa.svg)
  <figcaption>Figur 1. Verktøy og datanivå · <a href="../figurer/1-verktoy-og-datanivaa.svg" download>Last ned SVG</a></figcaption>
</figure>

## Guidene

| Guide | Merke | Hva den handler om |
|---|---|---|
| [Regler for KI-verktøy i SSB](https://ki-praksis.intern.ssb.no/praksis/regler-for-ki-bruk) | <span class="status kp">Fra ki-praksis</span> | Godkjente modeller, ingen autopilot, ansvar, hvem som får lisens og oppsett per klient. Dekker alt vi foreslo i versjon 2.1. |
| [Data, hemmeligheter og personvern](https://ki-praksis.intern.ssb.no/praksis/data-og-personvern) | <span class="status endres">Endres</span> | Ekte data, fødselsnumre, hemmeligheter, produksjonsdata og Content Exclusion. **Forslag:** tillegg om upubliserte tall, se [Data og taushetsplikt](data.md). |
| [KI-kompetanse](kompetanse.md) | <span class="status nytt">Nytt</span> | Kravet i KI-forordningen, og hvordan opplæringen henger sammen med portalen. |
| [Endringslogg](endringslogg.md) | <span class="status nytt">Nytt</span> | Hva som er endret, og når. |

## Hva som er dekket, og av hva

| Tema | Kilde | Status |
|---|---|---|
| Godkjente modeller, ingen autopilot, ansvar | ADR0035 | Akseptert |
| Copilot Business, hvem som får lisens | ADR0038 | Akseptert |
| `AGENTS.md` i alle repoer der teamet bruker agenter | ADR0039 | **Foreslått** |
| Håndheving i GitHub: beskyttet gren, påkrevd gjennomgang, secret scanning | ADR0039, retningslinjene i github-copilot punkt 7 | Foreslått / veiledende |
| Ikke ekte data, personopplysninger eller hemmeligheter til agenten | Retningslinjene i github-copilot punkt 5–6, *data-og-personvern* | Veiledende |
| Upubliserte tall | Ingen | <span class="status avklares">Mangler</span> |

## ADR0039 er et forslag

ki-praksis skriver at `AGENTS.md` er «påkrevd i SSB», og viser til ADR0039 i sju guider. ADR-en har status *foreslått*. Det kan godt bli vedtatt slik, men portalen bør ikke si det før det er det. En portal som bygger troverdigheten sin på kilder, må vise forskjellen mellom vedtatt og foreslått.

<span class="status endres">Endres</span> Forslaget løses med én endring i koden, ikke i sju guider. Se punkt 1 i [Endringer](../forslag/endringer.md).

## Hullet: upubliserte tall

Retningslinjene i github-copilot dekker mikrodata og personopplysninger godt. De dekker ikke aggregerte tall som ennå ikke er publisert. Slike tall er ikke personopplysninger, men de skal ikke ut før publisering. Det naturlige stedet å tette hullet er punkt 6 i retningslinjene, som Tech Lead Forum eier. Se [Data og taushetsplikt](data.md).

## Kildene

| Kilde | Status | Dato | Eier | Gjelder |
|---|---|---|---|---|
| [ADR0035 – Retningslinjer for sikker koding](https://github.com/statisticsnorway/adr/blob/main/docs/0035-retningslinjer-for-sikker-koding.md) | Akseptert | 22.09.2025 | Tech leads, Sikkerhetssenteret, seksjon for IT-arkitektur | Applikasjonsutvikling i avdeling 700 |
| [ADR0038 – Bruk av agentiske kodeverktøy i applikasjonsutvikling](https://github.com/statisticsnorway/adr/blob/main/docs/0038-bruk-av-agentiske-kodeverktøy-i-applikasjonsutvikling.md) | Akseptert | 24.04.2026 | Tech Lead Forum, AM700 | Utviklere på ekspertteam med tech lead |
| [ADR0039 – Standardiserte agentinstruksjonsfiler i repoer](https://github.com/statisticsnorway/adr/blob/main/docs/0039-standardiserte-agentinstruksjonsfiler-i-repoer.md) | **Foreslått** | 05.10.2026 | Tech Lead Forum, AM700 | Alle repoer i SSB der teamet bruker KI-kodeagenter |
| [Retningslinjene i github-copilot](https://github.com/statisticsnorway/github-copilot/blob/main/guidelines.md) | Veiledende | – | Tech Lead Forum | Instruksjonsfiler i SSB-repoer |

Repoene er interne. Lenkene virker for dem som har tilgang til statisticsnorway på GitHub.
