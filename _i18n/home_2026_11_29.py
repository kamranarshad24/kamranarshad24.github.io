"""Translations for the 29 Nov 2026 homepage audit fixes (order, focus, plain wording).
Writes _i18n/chunks/<lang>-31.tsv. Order of each tuple: de, fr, es, it, nl, pt."""
import os

LANGS = ["de", "fr", "es", "it", "nl", "pt"]
HERE = os.path.dirname(os.path.abspath(__file__))

T = {
"47f8dd47c09a": (
  "<t0>Ergebnisse</t0> <t1>Leistungen</t1> <t2>Bewertungen</t2> <t3>Über mich</t3> <t4>Ratgeber</t4> <t5>FAQ</t5> <t6>Kostenloser Audit</t6>",
  "<t0>Résultats</t0> <t1>Services</t1> <t2>Avis</t2> <t3>À propos</t3> <t4>Guides</t4> <t5>FAQ</t5> <t6>Audit gratuit</t6>",
  "<t0>Resultados</t0> <t1>Servicios</t1> <t2>Opiniones</t2> <t3>Sobre mí</t3> <t4>Guías</t4> <t5>FAQ</t5> <t6>Auditoría gratis</t6>",
  "<t0>Risultati</t0> <t1>Servizi</t1> <t2>Recensioni</t2> <t3>Chi sono</t3> <t4>Guide</t4> <t5>FAQ</t5> <t6>Audit gratuito</t6>",
  "<t0>Resultaten</t0> <t1>Diensten</t1> <t2>Reviews</t2> <t3>Over mij</t3> <t4>Gidsen</t4> <t5>FAQ</t5> <t6>Gratis audit</t6>",
  "<t0>Resultados</t0> <t1>Serviços</t1> <t2>Avaliações</t2> <t3>Sobre</t3> <t4>Guias</t4> <t5>FAQ</t5> <t6>Auditoria gratuita</t6>"),
"197101e9db29": ("Menü öffnen", "Ouvrir le menu", "Abrir el menú", "Apri il menu", "Menu openen", "Abrir o menu"),
"d2d4e10c16dc": (
  "<t0>Kostenlosen Audit sichern →</t0>", "<t0>Obtenir mon audit gratuit →</t0>", "<t0>Consigue tu auditoría gratuita →</t0>",
  "<t0>Richieda l'audit gratuito →</t0>", "<t0>Vraag uw gratis audit aan →</t0>", "<t0>Peça sua auditoria gratuita →</t0>"),
"d51569fcf5bd": (
  "Lieber kurz chatten? <t0>Schreiben Sie mir auf WhatsApp</t0>",
  "Vous préférez échanger rapidement ? <t0>Écrivez-moi sur WhatsApp</t0>",
  "¿Prefieres hablar rápido? <t0>Escríbeme por WhatsApp</t0>",
  "Preferisce due parole veloci? <t0>Mi scriva su WhatsApp</t0>",
  "Liever even snel chatten? <t0>Stuur me een WhatsApp</t0>",
  "Prefere uma conversa rápida? <t0>Fale comigo no WhatsApp</t0>"),
"57c3c5d6d9eb": (
  "<t0>★★★★★</t0> <t1><t2>5,0</t2> aus 50 Google-Bewertungen auf einem Kundenprofil, das ich betreue</t1> <t3><t4>59 gebuchte Aufträge</t4> erfasst für einen Teppichreiniger in Großbritannien</t3> <t5>Google-Ads-zertifiziert</t5>",
  "<t0>★★★★★</t0> <t1><t2>5,0</t2> sur 50 avis Google d'une fiche client que je gère</t1> <t3><t4>59 interventions réservées</t4> suivies pour un nettoyeur de moquettes au Royaume-Uni</t3> <t5>Certifié Google Ads</t5>",
  "<t0>★★★★★</t0> <t1><t2>5,0</t2> en 50 reseñas de Google de un perfil de cliente que gestiono</t1> <t3><t4>59 trabajos reservados</t4> registrados para una empresa de limpieza de alfombras del Reino Unido</t3> <t5>Certificado en Google Ads</t5>",
  "<t0>★★★★★</t0> <t1><t2>5,0</t2> su 50 recensioni Google di un profilo cliente che gestisco</t1> <t3><t4>59 lavori prenotati</t4> tracciati per un'impresa di pulizia moquette nel Regno Unito</t3> <t5>Certificato Google Ads</t5>",
  "<t0>★★★★★</t0> <t1><t2>5,0</t2> uit 50 Google-reviews op een klantprofiel dat ik beheer</t1> <t3><t4>59 geboekte klussen</t4> gevolgd voor een tapijtreiniger in het VK</t3> <t5>Google Ads-gecertificeerd</t5>",
  "<t0>★★★★★</t0> <t1><t2>5,0</t2> em 50 avaliações no Google de um perfil de cliente que eu gerencio</t1> <t3><t4>59 serviços agendados</t4> rastreados para uma empresa de limpeza de carpetes no Reino Unido</t3> <t5>Certificado em Google Ads</t5>"),
"c7ef40ca5585": ("<t0></t0>WAS ICH ZUERST BEHEBE", "<t0></t0>CE QUE JE CORRIGE D'ABORD", "<t0></t0>LO QUE ARREGLO PRIMERO",
  "<t0></t0>COSA SISTEMO PER PRIMA", "<t0></t0>WAT IK EERST OPLOS", "<t0></t0>O QUE EU CORRIJO PRIMEIRO"),
"5e5278212b08": ("<t0>01: Ergebnisse</t0>", "<t0>01 : Résultats</t0>", "<t0>01: Resultados</t0>", "<t0>01: Risultati</t0>",
  "<t0>01: Resultaten</t0>", "<t0>01: Resultados</t0>"),
"259ead6fb72c": ("Handwerk &amp; lokale Dienstleister", "Artisans &amp; services locaux", "Oficios y servicios locales",
  "Artigiani e servizi locali", "Vakmensen &amp; lokale diensten", "Prestadores e serviços locais"),
"ce161637e27d": ("Praxen &amp; Zahnärzte", "Cliniques &amp; dentistes", "Clínicas y dentistas", "Cliniche e dentisti",
  "Klinieken &amp; tandartsen", "Clínicas e odontologia"),
"ab6865520e5f": (
  "<t0>🇬🇧 UK</t0> <t1>WordPress</t1> <t2>Google Ads + Maps</t2>",
  "<t0>🇬🇧 R.-U.</t0> <t1>WordPress</t1> <t2>Google Ads + Maps</t2>",
  "<t0>🇬🇧 Reino Unido</t0> <t1>WordPress</t1> <t2>Google Ads + Maps</t2>",
  "<t0>🇬🇧 Regno Unito</t0> <t1>WordPress</t1> <t2>Google Ads + Maps</t2>",
  "<t0>🇬🇧 VK</t0> <t1>WordPress</t1> <t2>Google Ads + Maps</t2>",
  "<t0>🇬🇧 Reino Unido</t0> <t1>WordPress</t1> <t2>Google Ads + Maps</t2>"),
"560a465746f4": (
  "Ein eigenes Plugin (<t0>LeadBridge</t0>) gebaut, damit Google Ads auf echte gebuchte Aufträge optimiert statt nur auf Formularanfragen, dann Google Ads, Search Console, Google Unternehmensprofil, LeadBridge und Clarity in <t1>einem Kunden-Dashboard</t1> zusammengeführt",
  "Création d'un plugin sur mesure (<t0>LeadBridge</t0>) pour que Google Ads optimise vers les vraies missions réservées et pas seulement vers les formulaires remplis, puis regroupement de Google Ads, Search Console, la fiche d'établissement Google, LeadBridge et Clarity dans <t1>un seul tableau de bord client</t1>",
  "Desarrollé un plugin propio (<t0>LeadBridge</t0>) para que Google Ads optimice hacia trabajos reservados reales y no solo hacia formularios enviados, y luego unifiqué Google Ads, Search Console, el Perfil de Empresa de Google, LeadBridge y Clarity en <t1>un único panel de cliente</t1>",
  "Creato un plugin su misura (<t0>LeadBridge</t0>) perché Google Ads ottimizzi verso lavori prenotati reali e non solo verso moduli inviati, poi riuniti Google Ads, Search Console, il Profilo dell'attività su Google, LeadBridge e Clarity in <t1>un'unica dashboard cliente</t1>",
  "Een eigen plugin gebouwd (<t0>LeadBridge</t0>) zodat Google Ads optimaliseert op echt geboekte opdrachten, niet alleen op ingevulde formulieren, en daarna Google Ads, Search Console, het Google Bedrijfsprofiel, LeadBridge en Clarity samengebracht in <t1>één klantdashboard</t1>",
  "Criei um plugin próprio (<t0>LeadBridge</t0>) para que o Google Ads otimize para serviços realmente agendados, não só formulários preenchidos, e depois reuni Google Ads, Search Console, o Perfil da Empresa no Google, LeadBridge e Clarity em <t1>um único painel para o cliente</t1>"),
"6d22f9d1489c": ("<t0>02: Leistungen</t0>", "<t0>02 : Services</t0>", "<t0>02: Servicios</t0>", "<t0>02: Servizi</t0>",
  "<t0>02: Diensten</t0>", "<t0>02: Serviços</t0>"),
"786c77aaf49e": (
  "Vollständige Einrichtung und laufende Pflege Ihres Google Unternehmensprofils, damit Sie in Maps und in der lokalen Suche erscheinen. Das ist der kaufbereiteste kostenlose Traffic, den ein lokales Unternehmen bekommen kann, und der, den die meisten halb fertig liegen lassen.",
  "Création et suivi complets de votre fiche d'établissement Google pour apparaître dans Maps et dans la recherche locale : le trafic gratuit le plus qualifié qu'une entreprise locale puisse obtenir, et celui que la plupart laissent à moitié terminé.",
  "Configuración y mantenimiento completos del Perfil de Empresa de Google para que aparezcas en Maps y en la búsqueda local: el tráfico gratuito con más intención de compra que puede conseguir un negocio local, y el que la mayoría deja a medias.",
  "Configurazione e cura complete del Profilo dell'attività su Google per comparire su Maps e nella ricerca locale: il traffico gratuito con più intenzione d'acquisto che un'attività locale possa ottenere, e quello che i più lasciano a metà.",
  "Volledige inrichting en onderhoud van uw Google Bedrijfsprofiel, zodat u in Maps en lokale zoekresultaten verschijnt: het gratis verkeer met de hoogste koopintentie dat een lokaal bedrijf kan krijgen, en het onderdeel dat de meesten half af laten.",
  "Configuração e manutenção completas do Perfil da Empresa no Google para você aparecer no Maps e na busca local: o tráfego gratuito com maior intenção que um negócio local pode ter, e o que a maioria deixa pela metade."),
"ed0fa50f4623": (
  "Jeder Anruf, jedes Formular und jede WhatsApp-Anfrage wird erfasst und der Suche oder Anzeige zugeordnet, von der sie kam, und die Werte gebuchter Aufträge gehen zurück an Google Ads. Dieser Teil zeigt Ihnen, was davon Ihnen tatsächlich Geld bringt.",
  "Chaque appel, formulaire et message WhatsApp est enregistré et relié à la recherche ou à l'annonce d'où il vient, et la valeur des interventions réservées est renvoyée à Google Ads. C'est cette partie qui vous montre ce qui vous rapporte vraiment de l'argent.",
  "Cada llamada, formulario y consulta por WhatsApp queda registrada y vinculada a la búsqueda o al anuncio del que vino, y el valor de los trabajos reservados se envía de vuelta a Google Ads. Esta es la parte que te dice qué de todo lo anterior te está haciendo ganar dinero.",
  "Ogni chiamata, modulo e richiesta WhatsApp viene registrata e collegata alla ricerca o all'annuncio da cui è arrivata, e il valore dei lavori prenotati torna a Google Ads. È questa la parte che Le dice cosa, tra tutto questo, Le sta facendo guadagnare.",
  "Elk telefoontje, formulier en WhatsApp-bericht wordt vastgelegd en gekoppeld aan de zoekopdracht of advertentie waar het vandaan kwam, en de waarde van geboekte klussen gaat terug naar Google Ads. Dit is het deel dat laat zien wat van het bovenstaande u echt geld oplevert.",
  "Cada ligação, formulário e contato pelo WhatsApp é registrado e ligado à busca ou ao anúncio de onde veio, e o valor dos serviços agendados volta para o Google Ads. É essa parte que mostra o que, de tudo isso, está trazendo dinheiro para você."),
"a45294a93368": ("Websites, die Anrufe bringen", "Des sites qui font sonner le téléphone", "Webs que generan llamadas",
  "Siti che portano telefonate", "Websites die telefoontjes opleveren", "Sites que geram ligações"),
"351b54084871": (
  "WordPress- und Shopify-Websites, die schnell laden, auf dem Smartphone funktionieren und Anrufen oder Buchen leicht machen, danach verbessert anhand von Aufzeichnungen echter Besuche statt Bauchgefühl.",
  "Des sites WordPress et Shopify qui se chargent vite, fonctionnent sur mobile et rendent l'appel ou la réservation faciles, puis améliorés grâce aux enregistrements de vraies visites, pas sur des suppositions.",
  "Webs en WordPress y Shopify que cargan rápido, funcionan en el móvil y ponen fácil llamar o reservar, y que luego se mejoran con grabaciones de visitas reales, no con suposiciones.",
  "Siti WordPress e Shopify che si caricano in fretta, funzionano su smartphone e rendono facile chiamare o prenotare, poi migliorati grazie alle registrazioni di visite reali, non a supposizioni.",
  "WordPress- en Shopify-websites die snel laden, goed werken op een telefoon en bellen of boeken makkelijk maken, en daarna verbeterd op basis van opnames van echte bezoeken, niet op giswerk.",
  "Sites em WordPress e Shopify que carregam rápido, funcionam bem no celular e facilitam ligar ou agendar, depois melhorados com gravações de visitas reais, não com achismo."),
"0dd642a6bee3": ("<t0>03: Ablauf</t0>", "<t0>03 : Méthode</t0>", "<t0>03: Proceso</t0>", "<t0>03: Metodo</t0>",
  "<t0>03: Werkwijze</t0>", "<t0>03: Processo</t0>"),
"eb6ede09a61e": (
  "Ob die Website neu gebaut, das Werbekonto umstrukturiert, Indexierungsprobleme behoben oder das Google Unternehmensprofil fertiggestellt werden muss: Ich repariere das Fundament, bevor darauf Geld ausgegeben wird, und sorge dafür, dass die Ergebnisse messbar sind.",
  "Qu'il s'agisse de reconstruire le site, de restructurer le compte publicitaire, de corriger des problèmes d'indexation ou de terminer la fiche d'établissement Google, je corrige les fondations avant de dépenser de l'argent dessus, et je m'assure que les résultats sont mesurables.",
  "Ya sea reconstruir la web, reestructurar la cuenta publicitaria, resolver problemas de indexación o terminar el Perfil de Empresa de Google: arreglo las bases antes de invertir dinero encima y me aseguro de que los resultados se puedan medir.",
  "Che si tratti di ricostruire il sito, ristrutturare l'account pubblicitario, risolvere problemi di indicizzazione o completare il Profilo dell'attività su Google, sistemo le fondamenta prima di spenderci sopra e mi assicuro che i risultati siano misurabili.",
  "Of dat nu betekent dat de website opnieuw gebouwd wordt, het advertentieaccount wordt herschikt, indexeringsproblemen worden opgelost of het Google Bedrijfsprofiel wordt afgemaakt. Ik leg eerst een goed fundament voordat er geld bovenop gaat, en zorg dat de resultaten meetbaar zijn.",
  "Seja refazer o site, reestruturar a conta de anúncios, corrigir problemas de indexação ou concluir o Perfil da Empresa no Google. Arrumo a base antes de investir dinheiro em cima dela e garanto que os resultados sejam mensuráveis."),
"6a5ad9bf6557": ("<t0>04: Kundenbewertungen</t0>", "<t0>04 : Avis clients</t0>", "<t0>04: Opiniones de clientes</t0>",
  "<t0>04: Recensioni dei clienti</t0>", "<t0>04: Klantreviews</t0>", "<t0>04: Avaliações de clientes</t0>"),
# reviews are translated, so the translations keep saying so (English dropped "unedited")
"e89e26664a17": ("Echte Worte von echten Kunden, aus dem Englischen übersetzt.", "De vrais mots de vrais clients, traduits de l'anglais.",
  "Palabras reales de clientes reales, traducidas del inglés.", "Parole vere di clienti veri, tradotte dall'inglese.",
  "Echte woorden van echte klanten, vertaald uit het Engels.", "Palavras reais de clientes reais, traduzidas do inglês."),
"7bdae5219025": ("<t0>05: Über mich</t0>", "<t0>05 : À propos</t0>", "<t0>05: Sobre mí</t0>", "<t0>05: Chi sono</t0>",
  "<t0>05: Over mij</t0>", "<t0>05: Sobre</t0>"),
"514161a8d2e5": (
  "Außerdem habe ich ein schlecht verwaltetes Google-Ads-Konto für eine Zahnarztpraxis neu aufgebaut: von weltweiter Ausrichtung ohne Tracking zu einem lokalen, reinen Suchkonto, das jedes Formular und jeden Anruf erfasst.",
  "J'ai aussi reconstruit un compte Google Ads mal géré pour une clinique dentaire : d'un ciblage mondial sans aucun suivi à un compte local, uniquement sur le Réseau de Recherche, qui enregistre chaque formulaire et chaque appel.",
  "También reconstruí una cuenta de Google Ads mal gestionada para una clínica dental: de una segmentación mundial sin seguimiento a una cuenta local, solo de búsqueda, que registra cada formulario y cada llamada.",
  "Ho anche ricostruito un account Google Ads gestito male per uno studio dentistico: da un targeting mondiale senza tracciamento a un account locale, solo sulla rete di ricerca, che registra ogni modulo e ogni chiamata.",
  "Ik heb ook een slecht beheerd Google Ads-account voor een tandartspraktijk opnieuw opgebouwd: van wereldwijde targeting zonder tracking naar een lokaal account, alleen in het zoeknetwerk, dat elk formulier en elk telefoontje vastlegt.",
  "Também reconstruí uma conta de Google Ads mal gerenciada para uma clínica odontológica: de uma segmentação mundial sem rastreamento para uma conta local, só de pesquisa, que registra cada formulário e cada ligação."),
"492f6b8b671c": ("budget_leak_found: <t0>30–40 % zurückgeholt</t0>", "budget_leak_found: <t0>30–40 % récupérés</t0>",
  "budget_leak_found: <t0>30–40 % recuperado</t0>", "budget_leak_found: <t0>30–40% recuperato</t0>",
  "budget_leak_found: <t0>30–40% teruggewonnen</t0>", "budget_leak_found: <t0>30–40% recuperado</t0>"),
"0d9b4255f3b7": (
  "<t0>Über mich</t0> <t1>Fallstudien</t1> <t2>Leistungen</t2> <t3>Google Ads</t3> <t4>Meta Ads</t4> <t5>E-Commerce PPC</t5> <t6>Local SEO</t6> <t7>Conversion Tracking</t7> <t8>Für Agenturen</t8> <t9>Ratgeber</t9> <t10>Bewertungen</t10> <t11>Datenschutz</t11> <t12>Cookie-Einstellungen</t12>",
  "<t0>À propos</t0> <t1>Études de cas</t1> <t2>Services</t2> <t3>Google Ads</t3> <t4>Meta Ads</t4> <t5>PPC e-commerce</t5> <t6>SEO local</t6> <t7>Suivi des conversions</t7> <t8>Pour les agences</t8> <t9>Guides</t9> <t10>Avis</t10> <t11>Confidentialité</t11> <t12>Paramètres des cookies</t12>",
  "<t0>Sobre mí</t0> <t1>Casos de estudio</t1> <t2>Servicios</t2> <t3>Google Ads</t3> <t4>Meta Ads</t4> <t5>PPC e-commerce</t5> <t6>SEO local</t6> <t7>Seguimiento de conversiones</t7> <t8>Para agencias</t8> <t9>Guías</t9> <t10>Opiniones</t10> <t11>Privacidad</t11> <t12>Configuración de cookies</t12>",
  "<t0>Chi sono</t0> <t1>Casi studio</t1> <t2>Servizi</t2> <t3>Google Ads</t3> <t4>Meta Ads</t4> <t5>PPC e-commerce</t5> <t6>SEO locale</t6> <t7>Tracciamento conversioni</t7> <t8>Per le agenzie</t8> <t9>Guide</t9> <t10>Recensioni</t10> <t11>Privacy</t11> <t12>Impostazioni cookie</t12>",
  "<t0>Over mij</t0> <t1>Cases</t1> <t2>Diensten</t2> <t3>Google Ads</t3> <t4>Meta Ads</t4> <t5>E-commerce PPC</t5> <t6>Lokale SEO</t6> <t7>Conversietracking</t7> <t8>Voor bureaus</t8> <t9>Gidsen</t9> <t10>Reviews</t10> <t11>Privacybeleid</t11> <t12>Cookie-instellingen</t12>",
  "<t0>Sobre</t0> <t1>Cases</t1> <t2>Serviços</t2> <t3>Google Ads</t3> <t4>Meta Ads</t4> <t5>Tráfego pago para e-commerce</t5> <t6>SEO local</t6> <t7>Rastreamento de conversões</t7> <t8>Para agências</t8> <t9>Guias</t9> <t10>Avaliações</t10> <t11>Política de privacidade</t11> <t12>Configurações de cookies</t12>"),
"262efa25bc72": ("<t0>© 2026 KAMRAN ARSHAD · ADS · SEO · WEB · TRACKING</t0>",) * 5 + ("<t0>© 2026 KAMRAN ARSHAD · ANÚNCIOS · SEO · WEB · RASTREAMENTO</t0>",),
}

if __name__ == "__main__":
    for i, lang in enumerate(LANGS):
        with open(os.path.join(HERE, "chunks", "%s-31.tsv" % lang), "w", encoding="utf-8", newline="\n") as f:
            for k, v in T.items():
                assert len(v) == 6, k
                f.write("%s\t%s\n" % (k, v[i]))
    print("wrote", len(T), "segments x", len(LANGS))
