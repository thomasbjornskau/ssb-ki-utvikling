# Bruk felles skills

<span class="status nytt">Nytt</span> Utkast til ny guide i ki-praksis, kategori `oppsett`, mellom *Lag skills* og *Lag egne agenter*.

<p class="ingress">En skill er en oppskrift agenten henter selv når oppgaven passer. Noen skills skriver teamet selv. Andre finnes allerede, enten som eksempler du kan kopiere, eller som ferdige skills du kan installere. Denne guiden forklarer forskjellen.</p>

## To steder, to måter

**Eksempler å kopiere: github-copilot.** Referanserepoet etter ADR0039 har seks skills under `examples/.github/skills/`: `commit-message`, `dependency-upgrade`, `klarsprak`, `pii-audit`, `readme-review` og `security-review`. De er generelle, og ment som utgangspunkt. Du kopierer dem inn i `.github/skills/` i ditt repo og tilpasser dem. Fra da av er de teamets filer.

**Ferdige skills å installere: ssb-agent-skills.** Et felles bibliotek med skills for statistikkproduksjon i SSB. Foreløpig finnes `ssb-klass`, som lærer agenten å bruke klassifikasjonene i KLASS gjennom pakken `ssb-klass-python`. Skillene installeres og oppdateres fra biblioteket, så forbedringer kommer til deg uten at du må kopiere på nytt.

## Hvilken skal jeg bruke?

- **Vil du ha en skill som passer ditt repo og din måte å jobbe på?** Kopier et eksempel fra github-copilot og tilpass det.
- **Trenger agenten kunnskap om et SSB-system**, som KLASS? Installer fra ssb-agent-skills, så får du forbedringene når de kommer.
- **Finnes det ingen?** Lag den selv, se *Lag skills*. Er den nyttig for andre, foreslå den for ett av de to stedene.

## Slik installerer du fra ssb-agent-skills

Repoet er internt. Logg inn på GitHub CLI først:

```bash
gh auth login
gh skill preview statisticsnorway/ssb-agent-skills ssb-klass
gh skill install statisticsnorway/ssb-agent-skills ssb-klass --agent opencode
gh skill update --all
```

<span class="status avklares">Avklares</span> Før guiden publiseres:

- Virker `gh skill` i Dapla Lab og på utviklermaskinene?
- README-en i ssb-agent-skills anbefaler å lime inn en personlig tilgangsnøkkel (PAT) ved innlogging. Er det i tråd med sikkerhetsrådene?
- Hvem eier biblioteket, og hva skal til for at en skill blir tatt inn?

## Det samme gjelder installerte skills

En installert skill er fortsatt en fil agenten følger i ditt repo. Les den før du installerer (`gh skill preview`), og les endringene når du oppdaterer. Reglene i ADR0035 gjelder som før: agenten skal be om godkjenning, og du er ansvarlig for det den gjør.
