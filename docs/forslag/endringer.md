# Endringer i ki-praksis

<p class="ingress">Versjon 2.2 bygger på koden og alle guidene i ki-praksis, ADR0035, ADR0038 og ADR0039, referanserepoet github-copilot og skill-biblioteket ssb-agent-skills. Listen er kortere enn i 2.1, fordi ki-praksis allerede har løst mye av det vi foreslo.</p>

## Endringer i ki-praksis

**1. Vis status på ADR-ene.** <span class="status endres">Endres</span>
ADR0039 er foreslått, men omtales som et krav i sju guider. Løsningen er én endring i koden, ikke sju i tekstene: legg til status i `src/lib/adr.ts`, og la `AdrTekst` og `remark-adr-links` skrive «ADR0039 (foreslått)» når en ADR ikke er akseptert. Da oppdateres alle omtalene automatisk den dagen ADR-en vedtas. «Påkrevd i SSB» i *Filer agentene leser* og *Sett opp Copilot i VS Code* endres for hånd til «foreslått krav».
*Hvor:* `src/lib/adr.ts`, `src/components/adr-tekst.tsx`, `src/lib/remark-adr-links.ts`. *Arbeid:* lite.

**2. Tillegg om upubliserte tall.** <span class="status endres">Endres</span>
Én linje i *Data, hemmeligheter og personvern*, med kilde i retningslinjene i github-copilot når de er oppdatert (se punkt A under). Forslag til tekst står på [Data og taushetsplikt](../regler/data.md).
*Hvor:* `content/guides/data-og-personvern.mdx`. *Arbeid:* lite.

**3. Hvem portalen er for.** <span class="status endres">Endres</span>
Én linje på forsiden om at stegene gjelder utviklere på ekspertteam (ADR0038), og en lenke for statistikere som skriver kode.
*Hvor:* `src/app/page.tsx`. *Arbeid:* lite.

**4. Ny guide: Bruk felles skills.** <span class="status nytt">Nytt</span>
Forklarer forskjellen mellom eksemplene i github-copilot (kopier og tilpass) og ssb-agent-skills (installer og oppdater). Fyller løftet om ferdige skills under «Kommer senere» på forsiden. Utkast: [Bruk felles skills](../repoet/felles-skills.md).
*Hvor:* `content/guides/bruk-felles-skills.mdx`, kategori `oppsett`. *Arbeid:* lite, når spørsmålene i punkt B er besvart.

**5. Ny guide: Bevisst bruk.** <span class="status nytt">Nytt</span>
Grønn og rød sone, oversatt til statistikkarbeid. Merkes som forslag. *Styrker og fallgruver* lenker videre. Utkast: [Bevisst bruk](../koding/bevisst-bruk.md).
*Hvor:* `content/guides/bevisst-bruk.mdx`, kategori `koding`. *Arbeid:* lite. På samme måte kan en kort guide om [KI-kompetanse](../regler/kompetanse.md) legges i `regler`.

**6. Ny kategori og ny status for statistikere.** <span class="status venter">Venter</span>
Kategorien `statistiker` i `guides.ts`, og statusen `venter` i `verktoy.json` for verktøy i Dapla Lab. Fylles når spørsmålene på [For statistikere](../statistikere/index.md) er avklart.
*Hvor:* `src/lib/guides.ts`, `src/lib/data.ts`, `content/data/verktoy.json`. *Arbeid:* middels.

**7. Endringslogg.** <span class="status nytt">Nytt</span>
En side som lister guidene etter `updated`. Gir mer verdi etter hvert som guidene endres.
*Hvor:* ny rute, for eksempel `/nytt`. *Arbeid:* lite. Kan vente.

## Utenfor ki-praksis

**A. Upubliserte tall i retningslinjene.** Ett punkt i `guidelines.md` punkt 6 i github-copilot. Eier: Tech Lead Forum. Forslag til tekst på [Data og taushetsplikt](../regler/data.md). Dette er forutsetningen for punkt 2.

**B. Eierskap til ssb-agent-skills.** Hvem eier biblioteket, hva skal til for at en skill tas inn, virker `gh skill` i Dapla Lab, og er rådet om å lime inn en personlig tilgangsnøkkel i tråd med sikkerhetsrådene? Biblioteket bør også ryddes for malkode (fizzbuzz, notebooks, config).

**C. Omfanget av ADR0039.** Beslutningen gjelder «alle repoer i SSB», konteksten gjelder applikasjonsutvikling. Bør avklares før ADR-en vedtas, fordi svaret avgjør om repoer i statistikkproduksjonen er omfattet.

**D. Statistikersporet.** Se spørsmålene på [For statistikere](../statistikere/index.md).

## Fjernet siden versjon 2.1

| Forslag i 2.1 | Hvorfor det er fjernet |
|---|---|
| Tabell over vedtatte regler | *Regler for KI-verktøy* har det allerede, i «Kortversjonen» |
| Slå sammen kategoriene til områder | De seks kategoriene i ki-praksis fungerer. «Gjør repoet klart for agenter» er det vi kalte Tilpasning |
| Tillegg om data i ADR0035 | Retningslinjene i github-copilot dekker mikrodata og personopplysninger. Bare upubliserte tall mangler, og det hører hjemme i retningslinjene (punkt A) |
| «Ikke tillatt» på verktøysiden | Står i *Regler for KI-verktøy* og *Zed, GitHub.com og klienter som avklares*, også coding agent |
| Figur over filene agentene leser | *Filer agentene leser* har en tabell med bedre grunnlag |
| Egne områder for Bevisst bruk og Nytt og innsikt | Bevisst bruk blir én guide. Innsikt kan vente |

## Det vi ikke foreslår å endre

Guidene ellers, kildekravet, datafilene for verktøy og modeller, Designsystemet, driften på NAIS og referanserepoet.

## Åpent spørsmål

**Figurene og Designsystemet.** Figurene her følger SSBs profil. Portalen bruker Designsystemet. Skal figurene tilpasses portalen, eller er SSB-profilen riktig for figurer?
