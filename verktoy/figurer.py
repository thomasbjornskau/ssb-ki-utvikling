"""Tegner oversiktsfigurene til nettstedet. Kjør: python3 verktoy/figurer.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from kf import Fig, ramme, boks, C, F_MELLOM, F_TEKST, STIPLET, FORSLAG

UT = os.path.join(os.path.dirname(__file__), "..", "docs", "figurer")
BUNN = "04.12.2026 · Versjon 2.2, skisse til diskusjon · KI-gruppen, avdeling 700"


def lagre(f, navn):
    open(os.path.join(UT, navn + ".svg"), "w", encoding="utf-8").write(f.svg())
    print("ok", navn)


# ---------------------------------------------------------------- 0
def f0():
    import json
    G = json.load(open("/tmp/guides.json"))
    sys.path.insert(0, os.path.dirname(__file__))
    from guidetabell import ENDRES
    f = Fig()
    ramme(f, "Samlet struktur for ki-praksis",
          "Seks kategorier beholdes, én kommer til. Tre nye guider og noen tillegg",
          ["Oversikt", "FORSLAG"], "Slik leser du figuren",
          [("Kategoriene beholdes", ["De seks kategoriene i ki-praksis", "fungerer. Én ny: statistikere."]),
           ("Ti guider endres", ["Seks bare fordi ADR0039 skal", "vises som foreslått. Det løses", "med én endring i koden."]),
           ("Tre nye guider", ["Bevisst bruk, felles skills og", "KI-kompetanse."]),
           ("Noe ligger utenfor", ["Upubliserte tall, eierskap til", "skills og omfanget av ADR0039", "avgjøres av andre."])],
          [("kp", "Fra ki-praksis"), ("endres", "Endres"), ("forslag", "Nytt"), ("uavklart", "Venter"), ("utenfor", "Utenfor ki-praksis")],
          BUNN)
    nye = {"regler": [(3, "KI-kompetanse"), (4, "endringslogg")], "koding": [(7, "bevisst-bruk")],
           "oppsett": [(5.5, "bruk-felles-skills")]}
    kat = [("start", "Kom i gang", [(0, "forside: for hvem", "endres")]), ("verktoy", "Verktøy og oppsett", [(9, "/verktoy: venter", "endres"), (10, "/modeller", "kp")]),
           ("regler", "Regler og rammer", []), ("koding", "Skrive kode med KI", []),
           ("kvalitet", "Kvalitet og gjennomgang", []), ("oppsett", "Gjør repoet klart", [])]
    cw, gap = 320, 20
    for i, (cid, navn, ekstra) in enumerate(kat):
        r, c = divmod(i, 4)
        x = 60 + c * (cw + gap)
        y = 196 if r == 0 else 536
        h = 322 if r == 0 else 450
        f.rect(x, y, cw, h, C["m1"], C["m5"], 1, 2)
        f.h(x + 20, y + 36, navn, 20)
        f.text(x + 20, y + 58, cid, 14, C["gra"])
        items = [(v["order"], k, "endres" if k in ENDRES else "kp") for k, v in G.items() if v["cat"] == cid]
        items += [(o, t, "forslag") for o, t in nye.get(cid, [])]
        items += ekstra
        for j, (_, t, typ) in enumerate(sorted(items, key=lambda z: z[0])):
            f.brikke(x + 20, y + 74 + j * 34, t, typ, 14)
    # statistikere
    x, y = 60 + 2 * (cw + gap), 536
    f.rect(x, y, cw, 450, C["l1"], C["l3"], 1, 2, FORSLAG)
    f.h(x + 20, y + 36, "For statistikere", 20, C["lt"])
    f.text(x + 20, y + 58, "statistiker, ny kategori", 14, C["gra"])
    for j, (t, typ) in enumerate([("kategorien", "forslag"), ("utkast fra v1", "uavklart"), ("verktøy i Dapla Lab", "uavklart"), ("lisens via S724", "uavklart")]):
        f.brikke(x + 20, y + 74 + j * 34, t, typ, 14)
    # utenfor
    x = 60 + 3 * (cw + gap)
    f.rect(x, y, cw, 450, C["ufyll"], C["ustrek"], 1, 2)
    f.h(x + 20, y + 36, "Utenfor ki-praksis", 20, C["gra"])
    f.text(x + 20, y + 58, "avgjøres av andre", 14, C["gra"])
    ut = [("A", "Upubliserte tall", ["github-copilot punkt 6,", "Tech Lead Forum"]),
          ("B", "Eier av ssb-agent-skills", ["og kriterier for", "å ta inn en skill"]),
          ("C", "Omfanget av ADR0039", ["alle repoer, eller bare", "applikasjonsutvikling?"]),
          ("D", "Statistikersporet", ["S724, Tech Lead Forum,", "Sikkerhetssenteret"])]
    for j, (b, t, l) in enumerate(ut):
        yy = y + 96 + j * 88
        f.text(x + 20, yy, b, 18, C["gra"], F_MELLOM, 700)
        f.h(x + 46, yy, t, 17, C["m5"])
        f.lines(x + 46, yy + 24, l, 15, C["gra"], lh=20)
    lagre(f, "0-samlet-struktur")


# ---------------------------------------------------------------- 1
def f1():
    f = Fig()
    ramme(f, "Verktøy og datanivå",
          "Verktøystatus og taushetsbelagte data har kilde. Åpent, internt og upubliserte tall er forslag",
          ["Oversikt", "FORSLAG"], "Fire ting å merke seg",
          [("Status har kilde", ["Tillatt, avklares og ikke tillatt", "kommer fra ADR0035, ADR0038", "og verktoy.json."]),
           ("Taushetsbelagt har kilde", ["Retningslinjene i github-copilot", "og data-og-personvern: ikke", "mikrodata eller personopplysninger."]),
           ("Upubliserte tall mangler", ["Aggregater før publisering er", "ikke nevnt. Forslag: tillegg i", "retningslinjene punkt 6."]),
           ("Dapla Lab er det åpne", ["Statistikere er utenfor", "ADR0038. Lisens via S724,", "seksjon for dataplattform."])],
          [("data", "Tillatt"), ("vilkar", "Med vilkår"), ("nei", "Ikke tillatt"), ("uavklart", "Avklares eller venter"), ("forslag", "Datanivå uten kilde")],
          BUNN)
    grupper = [("Tillatt", "ADR0038", ["VS Code", "OpenCode", "Zed", "GitHub.com"], "kp"),
               ("Avklares", "tech leads avgjør", ["JetBrains", "Copilot CLI"], "uavklart"),
               ("Venter", "lisens via S724", ["JupyterLab", "RStudio, Positron"], "uavklart"),
               ("Ikke tillatt", "ADR0035", ["private abonnement", "autonome agenter"], "nei")]
    rad = [("Åpent", ["Publisert statistikk,", "åpen kode"]), ("Internt", ["Kode uten data,", "dokumentasjon, metadata"]),
           ("Taushetsbelagt", ["Mikrodata,", "personopplysninger"]), ("Upubliserte tall", ["Tabeller og aggregater", "før publisering"])]
    V = [[("Ja", "", "ja"), ("?", "avklares", "uavklart"), ("?", "venter", "uavklart"), ("Nei", "", "nei")],
         [("Med vilkår", "uten URL-er og hemmeligheter", "vilkar"), ("?", "avklares", "uavklart"), ("?", "venter", "uavklart"), ("Nei", "", "nei")],
         [("Nei", "", "nei"), ("Nei", "", "nei"), ("?", "kode og data", "uavklart"), ("Nei", "", "nei")],
         [("Nei", "", "nei"), ("Nei", "", "nei"), ("Nei", "", "nei"), ("Nei", "", "nei")]]
    x0, y0, cw, ch, hh = 300, 196, 270, 148, 196
    for j, (navn, kilde, verk, typ) in enumerate(grupper):
        x = x0 + j * cw
        if typ == "kp":
            f.rect(x + 6, y0, cw - 12, hh - 14, C["m1"], C["m5"], 1, 2); tc = C["m5"]
        elif typ == "nei":
            f.rect(x + 6, y0, cw - 12, hh - 14, C["ufyll"], C["ustrek"], 1, 2); tc = C["m5"]
        else:
            f.rect(x + 6, y0, cw - 12, hh - 14, C["hvit"], C["ustrek"], 1, 2, STIPLET); tc = C["gra"]
        f.h(x + 24, y0 + 38, navn, 21, tc)
        f.text(x + 24, y0 + 64, kilde, 15, C["gra"])
        cx, cy = x + 24, y0 + 80
        for v in verk:
            w = len(v) * 14 * 0.58 + 24
            if cx + w > x + cw - 14:
                cx, cy = x + 24, cy + 36
            ct = {"kp": "kp", "uavklart": "uavklart", "nei": "flate"}[typ]
            f.brikke(cx, cy, v, ct, 14)
            cx += w + 8
    f.h(82, y0 + 38, "Data", 18, C["g4"])
    f.text(82, y0 + 64, "nedover", 15, C["gra"])
    for i, (navn, tx) in enumerate(rad):
        y = y0 + hh + i * ch
        f.rect(60, y + 6, 5, ch - 12, C["g4"], "none", 0, 0)
        f.h(82, y + 40, navn, 20, C["g4"])
        f.lines(82, y + 70, tx, 15, C["m5"], lh=21)
        for j in range(4):
            t, u, typ = V[i][j]
            x = x0 + j * cw
            cx, cy = x + cw / 2, y + ch / 2
            if typ == "ja":
                f.rect(x + 6, y + 6, cw - 12, ch - 12, C["g1"], C["g4"], 1, 2); tc = C["g4"]
            elif typ == "vilkar":
                f.rect(x + 6, y + 6, cw - 12, ch - 12, C["hvit"], C["g4"], 1, 2)
                f.rect(x + 6, y + 6, 5, ch - 12, C["g4"], "none", 0, 0); tc = C["g4"]
            elif typ == "nei":
                f.rect(x + 6, y + 6, cw - 12, ch - 12, C["ufyll"], C["ustrek"], 1, 2); tc = C["rod"]
            else:
                f.rect(x + 6, y + 6, cw - 12, ch - 12, C["hvit"], C["ustrek"], 1, 2, STIPLET); tc = C["gra"]
            f.text(cx, cy + (0 if u else 10), t, 26, tc, F_MELLOM, 700, "middle")
            if u:
                f.text(cx, cy + 32, u, 15, C["m5"] if typ != "uavklart" else C["gra"], anchor="middle")
    # datanivåene er forslag: lilla stiplet ramme rundt radetikettene
    f.rect(54, y0 + hh + 2, 232, 2 * ch - 4, "none", C["l3"], 1, 2, FORSLAG)
    f.rect(54, y0 + hh + 3 * ch + 2, 232, ch - 4, "none", C["l3"], 1, 2, FORSLAG)
    lagre(f, "1-verktoy-og-datanivaa")


# ---------------------------------------------------------------- 2
def f2():
    f = Fig()
    ramme(f, "To innganger, ett felles grunnlag",
          "Utviklere følger guidene i ki-praksis. Statistikere er formelt utenfor, men i gang nedenfra",
          ["Oversikt", "FORSLAG"], "Hvorfor to innganger",
          [("Utviklere: finnes", ["Guidene i ki-praksis dekker", "veien fra tilgang til review.", "ADR0038 gjelder her."]),
           ("Statistikere: i gang nedenfra", ["Utenfor ADR0038, men ADR0039,", "referanserepoet og ssb-agent-", "skills peker inn. Må avklares."]),
           ("Samme vane til slutt", ["Begge spor ender i kontroll før", "bruk: forstå, teste, sammenligne."]),
           ("Reglene ligger under", ["Ingen av stegene kan gi mer", "rom enn reglene gir."])],
          [("rolle", "Hvem"), ("flate", "Steg, med guide i ki-praksis"), ("uavklart", "Venter"), ("data", "Felles vane"), ("pil", "Rekkefølge")],
          BUNN)
    spor = [
        (80, "Utvikler", "plattform, tjenester, avd. 700",
         [("Kom i gang", "kom-i-gang"), ("Sett opp verktøyet", "oppsett-vs-code, oppsett-opencode"),
          ("Gi agenten kontekst", "skriv-agents-md, ADR0039 (foreslått)"), ("Store endringer med plan", "store-endringer")]),
        (740, "Statistiker som koder", "Dapla · utenfor ADR0038 · i gang nedenfra",
         [("Lisens via S724", "ADR0038, for andre enn utviklere"), ("AGENTS.md med Boundaries", "ADR0039 (foreslått), eksempel: ssb-reiseliv"),
          ("Felles skills", "ssb-agent-skills, med OpenCode"), ("Faglige valg selv", "metode, plausibilitet, prikking")]),
    ]
    bw = 600
    for x, navn, under, steg in spor:
        venter = x > 400
        f.rect(x, 196, bw, 92, C["l1"], C["l3"], 1, 2, FORSLAG if venter else None)
        f.rect(x, 196, 5, 92, C["l3"], "none", 0, 0)
        f.h(x + 26, 236, navn, 22, C["lt"])
        f.text(x + 26, 268, under, 16, C["m5"])
        y = 318
        for i, (a, b) in enumerate(steg):
            f.arrow([(x + bw / 2, y - 28), (x + bw / 2, y - 2)])
            if venter:
                f.rect(x + 40, y, bw - 80, 76, C["hvit"], C["ustrek"], 1, 2, STIPLET)
            else:
                f.rect(x + 40, y, bw - 80, 76, C["m1"], C["m5"], 1, 2)
            f.text(x + 70, y + 46, str(i + 1), 22, C["gra"], "Roboto, Arial, sans-serif", 700, "middle")
            f.h(x + 96, y + 34, a, 19)
            f.text(x + 96, y + 60, b, 16, C["gra"])
            y += 104
        f.arrow([(x + bw / 2, y - 28), (x + bw / 2 + (1 if x > 400 else -1) * 0, y + 8)])
    # felles kontroll
    yk = 744 + 8
    f.rect(80, yk, 1260, 112, C["g1"], C["g4"], 1, 2)
    f.rect(80, yk, 1260, 5, C["g4"], "none", 0, 0)
    f.h(110, yk + 46, "Kontroll før bruk", 22, C["g4"])
    f.text(110, yk + 80, "verifiser-og-test · gjennomga-ki-kode · forstå hver linje før du bruker den", 17, C["m5"])
    # retningslinjer
    f.rect(80, 884, 1260, 82, C["m5"], "none", 0, 2)
    f.h(110, 934, "Regler", 20, C["hvit"])
    f.text(220, 934, "regler-for-ki-bruk · data-og-personvern · beskytt-repoet · ADR0035, ADR0038", 17, C["hvit"])
    lagre(f, "2-kom-i-gang")


# ---------------------------------------------------------------- 3
def f3():
    f = Fig()
    ramme(f, "Grønn og rød sone i statistikkarbeid",
          "Hvor KI sparer tid, og hvor det å gjøre jobben selv er selve verdien",
          ["Oversikt", "Diskusjon"], "Slik bruker du skillet",
          [("Grønn sone: la KI gjøre det", ["Du vet hva svaret skal bli,", "og ser raskt om det er riktig."]),
           ("Rød sone: gjør det selv først", ["Her bygges forståelsen av", "statistikken. KI kan støtte,", "men ikke tenke for deg."]),
           ("Grensen er personlig", ["Den flytter seg når du lærer.", "Nyansatte bør ha mer i rød sone."]),
           ("Tre vaner", ["Prøv selv først. Generer, så", "forstå. Merk når du slutter", "å forstå."])],
          [("data", "Grønn sone: KI gjør jobben"), ("rolle", "Rød sone: du gjør jobben"), ("flate", "Vane")],
          BUNN)
    gx, rx, w, y0 = 60, 740, 640, 196
    f.rect(gx, y0, w, 560, C["g1"], C["g4"], 1, 2)
    f.rect(gx, y0, w, 5, C["g4"], "none", 0, 0)
    f.h(gx + 28, y0 + 52, "Grønn sone", 26, C["g4"])
    f.text(gx + 28, y0 + 84, "KI sparer tid, du mister ikke noe du trenger", 17, C["m5"])
    f.rect(rx, y0, w, 560, C["l1"], C["l3"], 1, 2)
    f.rect(rx, y0, w, 5, C["l3"], "none", 0, 0)
    f.h(rx + 28, y0 + 52, "Rød sone", 26, C["lt"])
    f.text(rx + 28, y0 + 84, "Den tankemessige jobben er verdien", 17, C["m5"])
    gron = ["Boilerplate og oppsett", "Oversette syntaks fra SAS eller R", "Syntetiske testdata",
            "Dokumentasjon for kode du forstår", "Formatere og rydde kode", "Utkast til tester", "Forklare en feilmelding"]
    rod = ["Feilsøke et tall som ikke stemmer", "Avgjøre om oversettelsen gir samme tall", "Velge og begrunne metode",
           "Plausibilitetskontroll av nye tall", "Forstå en ny datakilde", "Bestemme hva som skal testes", "Kjernelogikk i produksjonsløpet"]
    for i, t in enumerate(gron):
        y = y0 + 116 + i * 62
        f.rect(gx + 28, y, w - 56, 50, C["hvit"], C["g4"], 1, 2)
        f.text(gx + 50, y + 32, t, 18, C["m5"])
    for i, t in enumerate(rod):
        y = y0 + 116 + i * 62
        f.rect(rx + 28, y, w - 56, 50, C["hvit"], C["l3"], 1, 2)
        f.text(rx + 50, y + 32, t, 18, C["m5"])
    # parpiler: samme arbeid, to sider
    for i, j in ((1, 1), (2, 3)):
        pass
    # grense
    f.line(720, y0 - 6, 720, y0 + 572, C["m5"], 2, "3 6")
    f.arrow([(720, 778), (668, 778)], C["m5"])
    f.arrow([(720, 778), (772, 778)], C["m5"])
    f.text(720, 806, "grensen flytter seg", 15, C["gra"], anchor="middle")
    # tre vaner
    vaner = [("Prøv selv først", "tre forsøk før du spør"), ("Generer, så forstå", "spør hvorfor, kan du forklare det?"),
             ("Merk når du slutter å forstå", "varselet er vanen, ikke enkelttilfellet")]
    vw = 420
    for i, (a, b) in enumerate(vaner):
        x = 60 + i * (vw + 30)
        f.rect(x, 834, vw, 132, C["m1"], C["m5"], 1, 2)
        f.text(x + 22, 876, f"Vane {i + 1}", 15, C["gra"])
        f.h(x + 22, 908, a, 20)
        f.text(x + 22, 940, b, 16, C["m5"])
    lagre(f, "3-bevisst-bruk")


# ---------------------------------------------------------------- 4
def f4():
    f = Fig()
    ramme(f, "To måter å dele på",
          "Kopier og tilpass fra github-copilot, eller installer og oppdater fra ssb-agent-skills",
          ["Oversikt", "Diskusjon"], "Hva valget betyr",
          [("Kopi: teamet eier", ["Teamet tilpasser og eier filen.", "Forbedringer kommer ikke av", "seg selv (ADR0039)."]),
           ("Installasjon: biblioteket eier", ["Forbedringer kommer med én", "kommando. Men da eier noen", "andre det agenten følger."]),
           ("Begge kan være riktige", ["Maler passer for kopi. SSB-", "kunnskap, som KLASS, passer", "for installasjon."]),
           ("Avklar", ["Hva deles hvordan, og hvem", "eier ssb-agent-skills?"])],
          [("flate", "Kilde"), ("data", "Fil i repoet"), ("rolle", "Eier"), ("uavklart", "Uavklart"), ("pil", "Deling"), ("pilstiplet", "Kommer ikke automatisk")],
          BUNN)
    # kilder
    boks(f, 60, 220, 520, 300, "github-copilot", ["Referanserepo etter ADR0039 (foreslått)", "Retningslinjer, mal for AGENTS.md,", "promptfiler og seks generelle skills"], "flate", size=24, tsize=17, accent=True)
    f.text(84, 440, "Eier", 15, C["gra"])
    f.brikke(84, 452, "Tech Lead Forum", "rolle", 15)
    boks(f, 60, 600, 520, 300, "ssb-agent-skills", ["Felles bibliotek, ingen ADR", "Skills med SSB-kunnskap for", "statistikkproduksjon. Foreløpig ssb-klass"], "flate", size=24, tsize=17, accent=True)
    f.text(84, 820, "Eier", 15, C["gra"])
    f.brikke(84, 832, "uavklart", "uavklart", 15)
    # repo
    rx, ry, rw, rh = 900, 220, 480, 680
    f.rect(rx, ry, rw, rh, C["hvit"], C["m5"], 1, 2)
    f.h(rx + 24, ry + 44, "Teamets repo", 24)
    filer = [("AGENTS.md", "teamet skriver selv"), (".github/copilot-instructions.md", "kopiert og tilpasset"),
             (".github/prompts/", "kopiert og tilpasset"), (".github/skills/", "kopiert og tilpasset")]
    for j, (fn, tx) in enumerate(filer):
        yy = ry + 80 + j * 82
        f.rect(rx + 24, yy, rw - 48, 64, C["g1"], C["g4"], 1, 2)
        f.text(rx + 44, yy + 28, fn, 17, C["m5"], F_MELLOM, 700)
        f.text(rx + 44, yy + 51, tx, 15, C["gra"])
    yy = ry + 80 + 4 * 82 + 30
    f.rect(rx + 24, yy, rw - 48, 64, C["g1"], C["g4"], 1, 2, STIPLET)
    f.text(rx + 44, yy + 28, "installerte skills", 17, C["m5"], F_MELLOM, 700)
    f.text(rx + 44, yy + 51, "fra biblioteket, med OpenCode", 15, C["gra"])
    f.brikke(rx + 24, ry + rh - 66, "teamet eier kopiene", "rolle", 15)
    # piler
    f.arrow([(582, 330), (896, 330)])
    f.text(739, 316, "kopier og tilpass", 16, C["m5"], anchor="middle")
    f.arrow([(582, 410), (896, 410)], C["gra"], dash=STIPLET)
    f.text(739, 440, "forbedringer kommer ikke automatisk", 15, C["gra"], anchor="middle")
    yi = ry + 80 + 4 * 82 + 30 + 32
    f.arrow([(582, yi), (896, yi)])
    f.text(739, yi - 38, "installer, og oppdater med", 16, C["m5"], anchor="middle")
    f.text(739, yi - 14, "gh skill update", 16, C["m5"], anchor="middle")
    lagre(f, "4-katalog")


# ---------------------------------------------------------------- 5
def f5():
    f = Fig()
    ramme(f, "Måle, lære, justere",
          "Innsikt gjør at retningslinjer og veiledning endres i takt med hvordan KI faktisk brukes",
          ["Oversikt", "FORSLAG"], "Hvorfor sløyfen",
          [("Vi vet lite i dag", ["Ikke hvor mange som bruker KI,", "til hva, til hvilken kostnad, eller", "om det hjelper."]),
           ("Enkelt først", ["Månedlige tall og en kort", "oppsummering. Ikke dashbord", "før vi vet hva som er nyttig."]),
           ("Spørsmål er data", ["Det folk lurer på, viser hva", "veiledningen mangler."]),
           ("Aldri enkeltpersoner", ["Tall per team bare når teamet", "er stort nok. Samme prinsipp", "som i statistikken."])],
          [("flate", "Steg i sløyfen"), ("data", "Kilde"), ("rolle", "Bruker"), ("pil", "Rekkefølge"), ("pilstiplet", "Gir grunnlag for")],
          BUNN)
    cx, cy = 730, 580
    noder = {
        "bruk": (cx, 250, "Bruk", ["i seksjonene og teamene"], "rolle"),
        "male": (cx + 400, cy, "Måle", ["bruk, kostnad,", "erfaring, avvik"], "flate"),
        "laere": (cx, 910, "Lære", ["nyheter hver måned,", "halvårlig gjennomgang"], "flate"),
        "justere": (cx - 400, cy, "Justere", ["retningslinjer,", "veiledning, katalog"], "flate"),
    }
    bw, bh = 300, 120
    for k, (x, y, t, l, typ) in noder.items():
        boks(f, x - bw / 2, y - bh / 2, bw, bh, t, l, typ, size=22, tsize=16)
    f.arrow([(cx + bw / 2 + 6, 250), (cx + 400, 250), (cx + 400, cy - bh / 2 - 4)])
    f.arrow([(cx + 400, cy + bh / 2 + 4), (cx + 400, 910), (cx + bw / 2 + 6, 910)])
    f.arrow([(cx - bw / 2 - 6, 910), (cx - 400, 910), (cx - 400, cy + bh / 2 + 4)])
    f.arrow([(cx - 400, cy - bh / 2 - 4), (cx - 400, 250), (cx - bw / 2 - 6, 250)])
    # kilder i midten
    f.h(cx, 440, "Kilder", 20, anchor="middle")
    kilder = ["Lisens- og bruksdata", "Repoer med tilpasninger", "Kartlegging etter KI-forordningen",
              "Spørreundersøkelse", "Spørsmål og avvik"]
    for i, k in enumerate(kilder):
        w = len(k) * 15 * 0.58 + 24
        f.brikke(cx - w / 2, 464 + i * 46, k, "data", 15)
    f.arrow([(cx + 190, 600), (cx + 244, 600)], C["gra"], dash=STIPLET)
    lagre(f, "5-innsikt")


# ---------------------------------------------------------------- 6
def f6():
    f = Fig()
    ramme(f, "Hva gruppen koordinerer",
          "KI-gruppen eier ikke reglene, kursene eller driften, men holder ki-praksis samlet",
          ["Oversikt", "FORSLAG"], "Gruppens rolle",
          [("Koordinere, ikke eie", ["Eierne av regler, opplæring og", "plattform er de samme som før."]),
           ("Ett sted å spørre", ["Gruppen svarer, eller finner", "den som kan svare."]),
           ("Samme ord overalt", ["Kurs, kartlegging og nettsted", "skal bruke de samme begrepene."]),
           ("Uavklart", ["Hvem eier strukturen og", "områdetekstene? Kanal for", "kontakt må på plass."])],
          [("rolle", "Gruppe og eiere"), ("flate", "Tiltak"), ("uavklart", "Uavklart"), ("pil", "Koordinerer"), ("pilstiplet", "Innspill")],
          BUNN)
    cx, cy = 730, 580
    f.rect(cx - 190, cy - 85, 380, 170, C["l1"], C["l3"], 2, 2)
    f.rect(cx - 190, cy - 85, 380, 5, C["l3"], "none", 0, 0)
    f.h(cx, cy - 22, "KI-gruppen", 26, C["lt"], "middle")
    f.text(cx, cy + 12, "avdeling 700", 17, C["m5"], anchor="middle")
    f.text(cx, cy + 44, "struktur i ki-praksis", 16, C["gra"], anchor="middle")
    bw, bh = 330, 150
    rundt = [
        (cx - 470, 270, "Regler", ["ADR0035, ADR0038 og", "ADR0039 (foreslått)"], "flate", "pil"),
        (cx, 250, "Opplæring", ["Copilot-kurs,", "KI for ledere"], "flate", "pil"),
        (cx + 470, 270, "AI Act-kartlegging", ["metodeledelsen,", "risikoklassifisering"], "flate", "pil"),
        (cx - 470, 890, "Tech Lead Forum", ["eier github-copilot og", "ADR0038–0039"], "flate", "pil"),
        (cx, 910, "Seksjonene", ["utviklere og statistikere", "som bruker verktøyene"], "rolle", "inn"),
        (cx + 470, 890, "ssb-agent-skills", ["felles skills for", "statistikk, eier uavklart"], "uavklart", "inn"),
    ]
    for x, y, t, l, typ, pil in rundt:
        boks(f, x - bw / 2, y - bh / 2, bw, bh, t, l, typ, size=21, tsize=16)
        # linje fra sentrum til boks
        sx = cx + (0 if x == cx else (150 if x > cx else -150))
        sy = cy - 85 if y < cy else cy + 85
        ex = x
        ey = y + bh / 2 + 4 if y < cy else y - bh / 2 - 4
        if pil == "pil":
            f.arrow([(sx, sy), (ex, ey)], C["m5"])
        else:
            f.arrow([(ex, ey), (sx, sy + (-4 if y < cy else 4))], C["gra"], dash=STIPLET)
    lagre(f, "6-gruppen")


if __name__ == "__main__":
    os.makedirs(UT, exist_ok=True)
    for fn in sys.argv[1:] or ["f0", "f1", "f2", "f3", "f4", "f5", "f6"]:
        globals()[fn]()
