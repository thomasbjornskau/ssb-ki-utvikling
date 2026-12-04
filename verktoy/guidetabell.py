"""Lager tabeller over guidene i ki-praksis per kategori, med merke. Grunnlag: /tmp/guides.json (fra ki-praksis-main)."""
import json
G = json.load(open("/tmp/guides.json"))
BASE = "https://ki-praksis.intern.ssb.no/praksis/"
KP = '<span class="status kp">Fra ki-praksis</span>'
EN = '<span class="status endres">Endres</span>'
NY = '<span class="status nytt">Nytt</span>'
A39 = "ADR0039 vises som foreslått"
ENDRES = {
    "kom-i-gang": A39, "oppsett-vs-code": A39, "oppsett-opencode": A39, "forbered-repoet": A39,
    "skriv-agents-md": A39, "beskytt-repoet": A39,
    "filer-agentene-leser": "«Påkrevd i SSB» blir «foreslått krav (ADR0039)»",
    "data-og-personvern": "Tillegg om upubliserte tall, se [Data og taushetsplikt](../regler/data.md)",
    "styrker-og-begrensninger": "Lenke videre til [bevisst bruk](../koding/bevisst-bruk.md)",
    "lag-skills": "Lenke til ny guide om [felles skills](../repoet/felles-skills.md)",
}
def tabell(cat, ekstra=()):
    rows = ["| Guide | Merke | Hva den handler om |", "|---|---|---|"]
    items = sorted([(v["order"], k, v) for k, v in G.items() if v["cat"] == cat])
    ins = sorted(ekstra)
    allr = [(o, "kp", k, v) for o, k, v in items] + [(o, "ny", t, d) for o, t, d in ins]
    for o, typ, k, v in sorted(allr, key=lambda x: x[0]):
        if typ == "kp":
            merk = EN if k in ENDRES else KP
            txt = v["desc"] + (f" **Forslag:** {ENDRES[k]}." if k in ENDRES else "")
            rows.append(f"| [{v['title']}]({BASE}{k}) | {merk} | {txt} |")
        else:
            rows.append(f"| {k} | {NY} | {v} |")
    return "\n".join(rows)
