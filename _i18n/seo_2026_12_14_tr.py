"""SEO audit 14 Dec 2026, translation side.
1) Add ONLY the new chunk files (<lang>-34.tsv) to <lang>.json, with placeholder checks.
   (Do not use `i18n.py merge`: it replays every old chunk and reverts later direct fixes.)
2) Override titles/descriptions of existing segments for NL/DE, per the Phase 1 audit (CTR fixes)."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i18n

HERE = i18n.HERE
segs = json.load(open(os.path.join(HERE, "segments.json"), encoding="utf-8"))
PH = re.compile(r"</?t\d+/?>")

def load(l): return json.load(open(os.path.join(HERE, l + ".json"), encoding="utf-8"))
def save(l, tr): json.dump(tr, open(os.path.join(HERE, l + ".json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=0, sort_keys=True)

OVERRIDES = {  # English source text -> {lang: new translation}
 "Local Services Ads vs Google Ads: Which Should You Use?": {"nl": "Lokaal adverteren op Google: LSA of Google Ads? (2026)"},
 "Local Services Ads charge per lead and Google Ads per click. Billing, control, setup and the 2026 Performance Max move compared, from an account I run.":
   {"nl": "Lokaal adverteren op Google: Local Services Ads betaalt u per lead, Google Ads per klik. Kosten, controle en inrichting vergeleken voor lokale bedrijven."},
 "Google Ads Conversion Tracking Not Working: Diagnostic Order": {"nl": "Google Ads conversietracking werkt niet? Zo vindt u de fout"},
 "Google Ads showing no conversions has a short list of causes. Here they are in diagnostic order, with a check for each and why a working tag can report nothing.":
   {"nl": "Google Ads krijgt kliks maar geen conversies? De oorzaken in diagnosevolgorde, met per stap een controle, en waarom een werkende tag toch niets meldt."},
 "When a Google Ads freelancer beats an agency, when it doesn't, and the questions to ask either one. I sell this service myself, so weigh that bias.":
   {"de": "Google Ads Freelancer oder Agentur? Wann ein Freelancer besser passt, wann nicht und welche Fragen Sie beiden stellen sollten, ehrlich verglichen."},
 "Google Ads management with calls, forms and booked jobs tracked back to each keyword. Free 15-minute account audit for UK, US, Canada and Australia.":
   {"nl": "Google Ads uitbesteden aan een specialist: telefoontjes, formulieren en geboekte opdrachten teruggekoppeld naar elk zoekwoord. Gratis audit van 15 minuten.",
    "de": "Google Ads Betreuung mit Anrufen, Formularen und gebuchten Aufträgen, zurückverfolgt bis zum Keyword. Kostenloses 15-Minuten-Audit für Firmen in DACH."},
 # DE: the new /de/google-ads-freelancer.html owns "Google Ads Freelancer"; the management page stops competing for it.
 "Google Ads Management for Small Businesses | Kamran Arshad": {"de": "Google Ads Betreuung für kleine Unternehmen | Kamran Arshad"},
}

def meta_desc(path):
    s = open(os.path.join(i18n.ROOT, path), encoding="utf-8").read()
    return re.search(r'<meta name="description" content="([^"]*)"', s).group(1)

if __name__ == "__main__":
    import html
    OVERRIDES[html.unescape(meta_desc("meta-ads-management.html"))] = {
        "nl": "Meta Ads-beheer voor Facebook en Instagram dat de cijfers van Meta naast uw echte bestellingen legt. Gratis audit van 15 minuten voor Nederland en België."}
    for l in i18n.LIVE:
        tr = load(l)
        fn = os.path.join(HERE, "chunks", l + "-34.tsv")
        added, bad = 0, []
        for line in open(fn, encoding="utf-8"):
            line = line.rstrip("\n")
            if not line.strip(): continue
            k, _, t = line.partition("\t")
            if k not in segs: bad.append(("unknown id", k)); continue
            if sorted(PH.findall(t)) != sorted(PH.findall(segs[k]["en"])): bad.append(("placeholders", k)); continue
            tr[k] = t; added += 1
        for en, by in OVERRIDES.items():
            if l in by:
                k = i18n.sid(i18n.norm(en))
                if k not in tr: bad.append(("override id not found", en[:50])); continue
                print("  %s override %s: %r -> %r" % (l, k, tr[k][:60], by[l][:60]))
                tr[k] = by[l]
        save(l, tr)
        print(l, "added", added, "problems", bad)
        if bad: sys.exit(1)
