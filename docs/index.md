# KI i utvikling i SSB

<p class="ingress">ki-praksis samler det du trenger for å bruke GitHub Copilot og andre agentiske kodeverktøy trygt i SSB: verktøy, modeller, regler og hvordan du gjør repoet klart for agenter. Dette nettstedet viser forslag til hva som kan legges til.</p>

!!! warning "Versjon 2.2: forslag til endringer i ki-praksis"
    Merkene viser hva som finnes i ki-praksis <span class="status kp">Fra ki-praksis</span>, hva som foreslås endret <span class="status endres">Endres</span>, hva som er nytt <span class="status nytt">Nytt</span> og hva som venter <span class="status venter">Venter</span>. Les [Om forslaget](forslag/index.md) først.

## Hvem portalen er for

<span class="status endres">Endres</span> Forslag til ny linje øverst på forsiden i ki-praksis:

> Portalen er skrevet for utviklere på ekspertteam, som får Copilot-lisens etter ADR0038. Skriver du kode i statistikkproduksjonen, se [For statistikere](statistikere/index.md).

## Kom i gang i fem steg

<span class="status kp">Fra ki-praksis</span> Stegene på forsiden i ki-praksis, med lenke til guiden for hvert:

1. **Få lisens.** Copilot Business er for utviklere på ekspertteam. [Kom i gang](https://ki-praksis.intern.ssb.no/praksis/kom-i-gang)
2. **Velg verktøy.** VS Code, OpenCode, Zed eller GitHub.com. [Verktøy](https://ki-praksis.intern.ssb.no/verktoy)
3. **Sett opp klienten trygt.** La godkjenning stå på. Agenten skal spørre før den kjører noe. [Sett opp VS Code](https://ki-praksis.intern.ssb.no/praksis/oppsett-vs-code)
4. **Gjør repoet klart.** Skriv en `AGENTS.md` og beskytt standardgrenen. [Skriv en god AGENTS.md](https://ki-praksis.intern.ssb.no/praksis/skriv-agents-md) <span class="status endres">ADR0039 er foreslått</span>
5. **Kjenn reglene.** Godkjente modeller, ingen autopilot, ingen ekte data i prompter. [Regler](https://ki-praksis.intern.ssb.no/praksis/regler-for-ki-bruk)

## Kategoriene

<figure class="figur" id="figur-0" markdown="span">
  [![Samlet struktur for ki-praksis. Seks kategorier og en ny for statistikere, med alle guidene plassert og merket](figurer/0-samlet-struktur.svg){ loading=lazy }](figurer/0-samlet-struktur.svg)
  <figcaption>Figur 0. Samlet struktur for ki-praksis · <a href="figurer/0-samlet-struktur.svg" download>Last ned SVG</a></figcaption>
</figure>

<div class="kort" markdown>
<div markdown>
[Kom i gang](kom-i-gang/index.md)

Fra lisens til første økt med en KI-agent.
</div>
<div markdown>
[Verktøy og oppsett](verktoy/index.md)

Klientene, med godkjenning slått på. Forslag: datanivå og verktøy som venter.
</div>
<div markdown>
[Regler og rammer](regler/index.md)

ADR-ene, data og personvern. Forslag: upubliserte tall og status på ADR0039.
</div>
<div markdown>
[Skrive kode med KI](koding/index.md)

Prompts, modeller og store endringer. Forslag: guide om bevisst bruk.
</div>
<div markdown>
[Kvalitet og gjennomgang](kvalitet/index.md)

Test, verifiser og gå gjennom det agenten har laget.
</div>
<div markdown>
[Gjør repoet klart for agenter](repoet/index.md)

AGENTS.md, instruksjoner, prompts og skills. Forslag: guide om felles skills.
</div>
<div markdown>
[For statistikere](statistikere/index.md)

Ny kategori. Formelt utenfor ADR0038, i praksis i gang.
</div>
</div>
