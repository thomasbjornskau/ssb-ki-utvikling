# For statistikere

<span class="status nytt">Nytt</span> Forslag til ny kategori i ki-praksis: `statistiker`.

<p class="ingress">De fleste som skriver kode i SSB, er statistikere. Formelt står de utenfor reglene for KI-kodeverktøy. I praksis er arbeidet i gang fra tre kanter. Denne kategorien skal gjøre det synlig, og samle det som gjelder kode i statistikkproduksjonen.</p>

## Formelt utenfor, i praksis i gang

**ADR0038 holder statistikerne utenfor.** Den gjelder utviklere på ekspertteam med en tech lead, som utvikler applikasjoner lokalt. Andre som trenger lisens, skal kontakte leveranseansvarlig: seksjonslederen i S724, seksjon for dataplattform.

Men tre ting peker den andre veien:

1. **ADR0039 gjelder alle repoer i SSB der teamet bruker KI-kodeagenter**, ikke bare applikasjonsutvikling. Et statistikkteam som bruker agenter, skal etter forslaget ha en `AGENTS.md`. ADR-en er foreslått, ikke vedtatt.
2. **Referanserepoet er laget med statistikk som eksempel.** Den utfylte `AGENTS.md` i github-copilot gjelder `ssb-reiseliv`, overnattingsstatistikken, med fortrolige mikrodata om foretak. Promptfilene forklarer SAS og R, og lager valideringsregler for innkommende data.
3. **ssb-agent-skills er et felles bibliotek med skills for statistikkproduksjon**, installert for OpenCode. Den første skillen, `ssb-klass`, lærer agenten å bruke KLASS.

Det formelle har ikke tatt igjen praksis. Det er ikke et problem i seg selv, men noen må ta stilling før det blir det.

## Spørsmål KI-gruppen bør få avklart

| Spørsmål | Hvem kan svare |
|---|---|
| Får statistikere lisens, og på hvilke vilkår? | S724, seksjon for dataplattform (ADR0038) |
| Hvilke verktøy er tillatt i Dapla Lab: OpenCode, VS Code, JupyterLab, RStudio? | Tech Lead Forum og S724 |
| Gjelder ADR0039 for repoer i statistikkproduksjonen? Beslutningen sier «alle repoer», konteksten sier applikasjonsutvikling | Tech Lead Forum, før ADR-en vedtas |
| Hvordan holdes data unna agentene når kode og data ligger i samme miljø? | Sikkerhetssenteret og S724 |
| Hvem eier ssb-agent-skills, og hva skal til for at en skill tas inn? | KI-gruppen kan foreslå |
| Krever KI i Dapla en egen vurdering? ADR0038 valgte bort Vertex AI, og Dapla kjører på Google Cloud | S724 |

## Det som allerede gjelder

Mye i ki-praksis gjelder statistikere like godt som utviklere: *Skriv presise prompts*, *Forstå eksisterende og eldre kode*, *Test og verifiser* og *Data, hemmeligheter og personvern*. Kategorien bør lenke dit, ikke skrive det på nytt. Det nye er det som gjelder notebooks, data i samme miljø og faglige valg.

## Utkast

Fra versjon 1 finnes et [utkast til inngang for statistikere](utkast.md): vis kode og struktur, aldri data; fem ting KI er god til; tre ting den ikke skal gjøre; et eksempel; og kontroll av tall. Utkastet er ikke forankret, men kan brukes når kategorien skal fylles.
