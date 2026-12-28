"""28 Dec 2026: home page hero, About and FAQ no longer list client countries. `en` edits index.html; `tr` adds the 3 translations."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i18n
ROOT = os.path.dirname(i18n.HERE)
EYE = ('<t0><t1></t1>FOR UK TRADES &amp; LOCAL SERVICE BUSINESSES</t0>', '<t0><t1></t1>FOR TRADES &amp; LOCAL SERVICE BUSINESSES</t0>')
ABOUT = "I work remotely from Islamabad. You deal with me directly, from the first audit to the weekly update."
FAQ = "I'm based in Islamabad, Pakistan, and work remotely with clients in other countries. Time zones haven't been an issue: I reply within a few hours during working hours."
TR = {
 "de": ("Ich arbeite remote aus Islamabad. Sie sprechen direkt mit mir, vom ersten Audit bis zum wöchentlichen Update.",
        "Ich sitze in Islamabad, Pakistan, und arbeite remote mit Kunden in anderen Ländern. Zeitzonen waren bisher kein Problem: Ich antworte während der Arbeitszeit innerhalb weniger Stunden."),
 "es": ("Trabajo en remoto desde Islamabad. Tratas directamente conmigo, desde la primera auditoría hasta el resumen semanal.",
        "Estoy en Islamabad, Pakistán, y trabajo en remoto con clientes de otros países. Las zonas horarias no han sido un problema: respondo en pocas horas dentro de mi horario laboral."),
 "fr": ("Je travaille à distance depuis Islamabad. Vous traitez directement avec moi, du premier audit au point hebdomadaire.",
        "Je suis basé à Islamabad, au Pakistan, et je travaille à distance avec des clients dans d'autres pays. Le décalage horaire n'a jamais posé problème : je réponds en quelques heures pendant mes heures de travail."),
 "it": ("Lavoro da remoto da Islamabad. Parla direttamente con me, dal primo audit all'aggiornamento settimanale.",
        "Ho sede a Islamabad, in Pakistan, e lavoro da remoto con clienti in altri Paesi. Il fuso orario non è mai stato un problema: rispondo entro poche ore durante l'orario di lavoro."),
 "nl": ("Ik werk op afstand vanuit Islamabad. U heeft direct contact met mij, van de eerste audit tot de wekelijkse update.",
        "Ik ben gevestigd in Islamabad, Pakistan, en werk op afstand met klanten in andere landen. Tijdzones zijn geen probleem geweest: ik reageer tijdens werktijd binnen enkele uren."),
 "pt": ("Trabalho remotamente de Islamabad. Você fala direto comigo, da primeira auditoria à atualização semanal.",
        "Estou baseado em Islamabad, no Paquistão, e trabalho remotamente com clientes em outros países. Fuso horário não tem sido problema: respondo em poucas horas durante o horário de trabalho."),
}
if sys.argv[1] == "en":
    p = os.path.join(ROOT, "index.html"); s = open(p, encoding="utf-8", newline="").read()
    def rep(a, b, n):
        global s
        assert s.count(a) == n, (a, s.count(a)); s = s.replace(a, b)
    rep("</span>FOR UK TRADES &amp; LOCAL SERVICE BUSINESSES", "</span>FOR TRADES &amp; LOCAL SERVICE BUSINESSES", 1)
    rep("I work remotely from Islamabad and take on clients in the <strong>UK, US, Canada and Australia</strong>.", "I work remotely from Islamabad.", 1)
    rep("I'm based in Islamabad, Pakistan, and work remotely. I take on clients in the UK, US, Canada and Australia, and I currently look after a UK local service business. Time zones", "I'm based in Islamabad, Pakistan, and work remotely with clients in other countries. Time zones", 2)
    open(p, "w", encoding="utf-8", newline="").write(s)
else:
    segs = json.load(open(os.path.join(i18n.HERE, "segments.json"), encoding="utf-8"))
    ids = {v["en"]: k for k, v in segs.items()}
    for l, (a, f) in TR.items():
        fn = os.path.join(i18n.HERE, l + ".json"); tr = json.load(open(fn, encoding="utf-8"))
        tr[ids[EYE[1]]] = tr[i18n.sid(EYE[0])]; tr[ids[ABOUT]] = a; tr[ids[FAQ]] = f
        json.dump(tr, open(fn, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=0, sort_keys=True)
    print("ok")
