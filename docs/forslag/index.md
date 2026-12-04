# Om forslaget

<p class="ingress">ki-praksis er portalen for KI i utvikling i SSB. Den har guidene, kildene og driften. Dette nettstedet er et verksted som viser hva som kan legges til eller endres der. Versjon 2.2 bygger på alt materialet, ikke bare på README og filnavn.</p>

!!! warning "Versjon 2.2, skisse til diskusjon"
    Målet er at det som vedtas, legges inn i ki-praksis på `ki-praksis.intern.ssb.no`, og at dette nettstedet arkiveres.

## Hva vi har lest

| Kilde | Hva | Status |
|---|---|---|
| ki-praksis | Koden, forsiden og alle 24 guidene | Driftes av teamet ki-plattform |
| ADR0035 | Retningslinjer for sikker koding | Akseptert |
| ADR0038 | Bruk av agentiske kodeverktøy i applikasjonsutvikling | Akseptert |
| ADR0039 | Standardiserte agentinstruksjonsfiler i repoer | **Foreslått** |
| github-copilot | Referanserepoet: retningslinjer, mal og eksempler | Eies av Tech Lead Forum |
| ssb-agent-skills | Felles bibliotek med skills for statistikkproduksjon | Eier uavklart |

## Hovedfunnene

1. **ki-praksis er godt forankret.** Reglene har kilder, og guidene dekker mer enn vi trodde i versjon 2.1. Det meste vi foreslo da, er allerede løst.
2. **ADR0039 omtales som vedtatt, men er et forslag.** Det kan rettes med én endring i koden.
3. **Ett hull om data: upubliserte tall.** Mikrodata og personopplysninger er dekket. Aggregerte tall før publisering er det ikke.
4. **Statistikerne er formelt utenfor, men i praksis i gang**, fra tre kanter: ADR0039, eksempelet i referanserepoet og ssb-agent-skills.
5. **To måter å dele på**: kopiere fra github-copilot, eller installere fra ssb-agent-skills. Begge kan være riktige, men det må sies hva som deles hvordan.

## Slik leser du merkene

| Merke | Betyr |
|---|---|
| <span class="status kp">Fra ki-praksis</span> | Finnes i ki-praksis, ingen endring foreslått |
| <span class="status endres">Endres</span> | Finnes i ki-praksis, med et forslag til tillegg eller endring |
| <span class="status nytt">Nytt</span> | Finnes ikke i ki-praksis |
| <span class="status venter">Venter</span> | Plassen er foreslått, men innholdet venter på en avklaring |

Lenker til ki-praksis virker bare på SSBs interne nett.

## Videre

- [Samlet struktur](struktur.md): kategoriene, guidene og hva som endres.
- [Endringer i ki-praksis](endringer.md): sju endringer i portalen og fire saker utenfor.
