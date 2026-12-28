"""28 Dec 2026, translation side: add ONLY chunk 35 to <lang>.json, with placeholder checks (never `i18n.py merge`)."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i18n
segs = json.load(open(os.path.join(i18n.HERE, "segments.json"), encoding="utf-8")); PH = re.compile(r"</?t\d+/?>")
for l in i18n.LIVE:
    fn = os.path.join(i18n.HERE, l + ".json"); tr = json.load(open(fn, encoding="utf-8")); n = 0
    for line in open(os.path.join(i18n.HERE, "chunks", l + "-35.tsv"), encoding="utf-8"):
        k, _, t = line.rstrip("\n").partition("\t")
        if not k: continue
        assert k in segs and sorted(PH.findall(t)) == sorted(PH.findall(segs[k]["en"])), (l, k)
        tr[k] = t; n += 1
    json.dump(tr, open(fn, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=0, sort_keys=True); print(l, n)
