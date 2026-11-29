"""Translations for the 29 Nov 2026 site audit (Mr Expert results, Field Notes -> Guides, small fixes).
Writes _i18n/chunks/<lang>-32.tsv for every segment still missing. Order of each tuple: de, fr, es, it, nl, pt.
Segments derived from an existing translation are built from that translation, so wording stays consistent."""
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i18n

LANGS = ["de", "fr", "es", "it", "nl", "pt"]
HERE = i18n.HERE

R = {  # "Between 3 July and 24 November 2026 the lead system logged 203 enquiries and 59 booked jobs worth £7,980, counting every source of enquiries, not only ads."
 "de": "Vom 3. Juli bis zum 24. November 2026 hat das Lead-System 203 Anfragen und 59 gebuchte Aufträge im Wert von £7.980 erfasst, gezählt über alle Anfragequellen, nicht nur Anzeigen.",
 "fr": "Entre le 3 juillet et le 24 novembre 2026, le système de suivi des demandes a enregistré 203 demandes et 59 interventions réservées d'une valeur de £7 980, toutes sources de demandes confondues, pas seulement les annonces.",
 "es": "Entre el 3 de julio y el 24 de noviembre de 2026, el sistema de contactos registró 203 consultas y 59 trabajos reservados por valor de £7.980, contando todas las fuentes de consultas, no solo los anuncios.",
 "it": "Tra il 3 luglio e il 24 novembre 2026 il sistema di gestione delle richieste ha registrato 203 richieste e 59 lavori prenotati per un valore di £7.980, contando tutte le fonti di richieste, non solo gli annunci.",
 "nl": "Van 3 juli tot 24 november 2026 registreerde het leadsysteem 203 aanvragen en 59 geboekte klussen ter waarde van £7.980, geteld over alle bronnen van aanvragen, niet alleen advertenties.",
 "pt": "Entre 3 de julho e 24 de novembro de 2026, o sistema de contatos registrou 203 contatos e 59 serviços agendados no valor de £7.980, contando todas as origens de contato, não só os anúncios.",
}
def withR(prefix, suffix=("",) * 6):
    return tuple(prefix[i] + R[l] + suffix[i] for i, l in enumerate(LANGS))

MANUAL = {
"ecd8460ce64a": withR((
  "Google-Suchkampagnen mit Conversion Tracking über den Tag Manager, ausgerichtet auf lokale Suchanfragen mit hoher Kaufabsicht, dazu ein Plugin, das die Werte gebuchter Aufträge an Google Ads zurückmeldet. ",
  "Des campagnes sur le Réseau de Recherche avec un suivi des conversions via Tag Manager, ciblant des recherches locales à forte intention, plus un plugin qui renvoie à Google Ads la valeur des interventions réservées. ",
  "Campañas de búsqueda de Google con seguimiento de conversiones mediante Tag Manager, dirigidas a búsquedas locales con alta intención, más un plugin que envía a Google Ads el valor de los trabajos reservados. ",
  "Campagne sulla Rete di ricerca con tracciamento delle conversioni tramite Tag Manager, rivolte a ricerche locali ad alta intenzione, più un plugin che rimanda a Google Ads il valore dei lavori prenotati. ",
  "Google-zoekcampagnes met conversietracking via Tag Manager, gericht op lokale zoekopdrachten met hoge intentie, plus een plugin die de waarde van geboekte klussen terugstuurt naar Google Ads. ",
  "Campanhas de Pesquisa no Google com rastreamento de conversões pelo Tag Manager, focadas em buscas locais de alta intenção, além de um plugin que envia ao Google Ads o valor dos serviços agendados. ")),
"06a30a3311b4": (
  "Das Unternehmen war kaum online präsent, ohne Tracking und ohne Anzeigen. Ich habe die Website mit WordPress neu gebaut, das Google Unternehmensprofil eingerichtet und optimiert, die Search Console verifiziert und ihre Indexierungsprobleme abgearbeitet.",
  "L'entreprise était à peine présente en ligne, sans suivi et sans publicité. J'ai refait le site sous WordPress, configuré et optimisé la fiche d'établissement Google, validé la Search Console et traité ses problèmes d'indexation.",
  "El negocio apenas tenía presencia online, sin seguimiento y sin anuncios. Rehíce la web en WordPress, configuré y optimicé el Perfil de Empresa de Google, verifiqué Search Console y resolví sus problemas de indexación.",
  "L'attività era quasi assente online, senza tracciamento e senza annunci. Ho rifatto il sito su WordPress, configurato e ottimizzato il Profilo dell'attività su Google, verificato Search Console e risolto i suoi problemi di indicizzazione.",
  "Het bedrijf was nauwelijks online te vinden, zonder tracking en zonder advertenties. Ik bouwde de website opnieuw in WordPress, richtte het Google Bedrijfsprofiel in en optimaliseerde het, verifieerde Search Console en loste de indexeringsproblemen op.",
  "A empresa quase não aparecia na internet, sem rastreamento e sem anúncios. Refiz o site em WordPress, configurei e otimizei o Perfil da Empresa no Google, verifiquei o Search Console e resolvi os problemas de indexação."),
"b8e01cd4b1b3": withR((
  "Außerdem habe ich für jede Leistung eine eigene Seite erstellt, von Teppichböden und Sofas bis zu Einzelteppichen und der Endreinigung bei Auszug, und eine Teppichreinigungsseite für jeden von 31 Orten rund um Slough. ",
  "J'ai aussi créé une page par service, du nettoyage de moquettes et de canapés aux tapis et au nettoyage de fin de bail, et une page de nettoyage de moquettes pour chacune des 31 villes autour de Slough. ",
  "También creé una página para cada servicio, desde la limpieza de alfombras y sofás hasta la limpieza de fin de alquiler, y una página de limpieza de alfombras para cada una de las 31 localidades alrededor de Slough. ",
  "Ho anche creato una pagina per ogni servizio, dalla pulizia di moquette e divani ai tappeti e alle pulizie di fine locazione, e una pagina sulla pulizia della moquette per ciascuna delle 31 località intorno a Slough. ",
  "Ik maakte ook een pagina voor elke dienst, van tapijt- en bankreiniging tot vloerkleden en eindschoonmaak bij verhuizing, en een tapijtreinigingspagina voor elk van 31 plaatsen rond Slough. ",
  "Também criei uma página para cada serviço, da limpeza de carpetes e sofás a tapetes e limpeza de fim de locação, e uma página de limpeza de carpetes para cada uma das 31 cidades ao redor de Slough. "), (
  " Ranking-Positionen nenne ich nicht, weil sie sich von Suche zu Suche und von Ort zu Ort ändern.",
  " Je ne cite pas de positions dans Google, car elles changent d'une recherche à l'autre et d'un endroit à l'autre.",
  " No doy posiciones en Google, porque cambian de una búsqueda a otra y de un lugar a otro.",
  " Non cito posizionamenti, perché cambiano da una ricerca all'altra e da un luogo all'altro.",
  " Ik noem geen posities in Google, omdat die per zoekopdracht en per plaats verschillen.",
  " Não cito posições no Google, porque elas mudam de uma busca para outra e de um lugar para outro.")),
"85bed8fa5ce6": withR((
  "Ein Standard-Tag-Manager-Container, ein Server-Side-Container, die darüber geleitete Conversions API, GA4 und Microsoft Clarity, dazu ein von mir geschriebenes Plugin, das den echten Auftragswert an Google Ads zurücksendet. ",
  "Un conteneur Tag Manager standard, un conteneur côté serveur, l'API Conversions transmise par celui-ci, GA4 et Microsoft Clarity, ainsi qu'un plugin que j'ai écrit pour renvoyer la valeur réelle des missions à Google Ads. ",
  "Un contenedor estándar de Tag Manager, un contenedor server-side, la API de Conversiones enviada a través de él, GA4 y Microsoft Clarity, más un plugin que escribí para devolver a Google Ads el valor real de cada trabajo. ",
  "Un contenitore Tag Manager standard, un contenitore server-side, la Conversions API instradata attraverso di esso, GA4 e Microsoft Clarity, più un plugin che ho scritto per rimandare a Google Ads il valore reale dei lavori. ",
  "Een standaard Tag Manager-container, een server-side container, de Conversions API daardoorheen geleid, GA4 en Microsoft Clarity, plus een plugin die ik schreef en die de echte opdrachtwaarde terugstuurt naar Google Ads. ",
  "Um contêiner padrão do Tag Manager, um contêiner server-side, a API de Conversões passando por ele, GA4 e Microsoft Clarity, além de um plugin que escrevi para enviar o valor real do serviço de volta ao Google Ads. ")),
"d04000c5495e": (
  "Kompletter digitaler Aufbau für einen Teppichreiniger in Slough: Website, Google Ads, Google Unternehmensprofil und Tracking. 203 Anfragen und 59 gebuchte Aufträge in weniger als fünf Monaten erfasst.",
  "Dispositif digital complet pour un nettoyeur de moquettes à Slough : site, Google Ads, fiche d'établissement Google et suivi. 203 demandes et 59 interventions réservées enregistrées en moins de cinq mois.",
  "Montaje digital completo para una empresa de limpieza de alfombras en Slough: web, Google Ads, Perfil de Empresa de Google y seguimiento. 203 consultas y 59 trabajos reservados registrados en menos de cinco meses.",
  "Progetto digitale completo per un'impresa di pulizia moquette a Slough: sito, Google Ads, Profilo dell'attività su Google e tracciamento. 203 richieste e 59 lavori prenotati registrati in meno di cinque mesi.",
  "Volledige digitale opbouw voor een tapijtreiniger in Slough: website, Google Ads, Google Bedrijfsprofiel en tracking. 203 aanvragen en 59 geboekte klussen geregistreerd in minder dan vijf maanden.",
  "Estrutura digital completa para uma empresa de limpeza de carpetes em Slough: site, Google Ads, Perfil da Empresa no Google e rastreamento. 203 contatos e 59 serviços agendados registrados em menos de cinco meses."),
"18cd59a153b0": (
  "<t0>Lokale SEO-Leistungsseiten</t0>: für jede Leistung eine eigene Seite erstellt (unter anderem Teppichboden-, Sofa-, Matratzen-, Polster-, Teppich-, Gewerbe- und Auszugsreinigung) und eine Teppichreinigungsseite für jeden von 31 Orten rund um Slough, von Reading bis West London",
  "<t0>Pages de services pour le SEO local</t0> : création d'une page par service (moquettes, canapés, matelas, tissus d'ameublement, tapis, locaux professionnels et nettoyage de fin de bail, entre autres) et d'une page de nettoyage de moquettes pour chacune des 31 villes autour de Slough, de Reading à l'ouest de Londres",
  "<t0>Páginas de servicios para SEO local</t0>: creé una página para cada servicio (alfombras y moquetas, sofás, colchones, tapicería, limpieza comercial y de fin de alquiler, entre otros) y una página de limpieza de alfombras para cada una de las 31 localidades alrededor de Slough, desde Reading hasta el oeste de Londres",
  "<t0>Pagine dei servizi per la SEO locale</t0>: creata una pagina per ogni servizio (moquette, divani, materassi, imbottiti, tappeti, locali commerciali e pulizie di fine locazione, tra gli altri) e una pagina sulla pulizia della moquette per ciascuna delle 31 località intorno a Slough, da Reading alla zona ovest di Londra",
  "<t0>Dienstpagina's voor lokale SEO</t0>: een eigen pagina voor elke dienst gemaakt (onder meer tapijt, banken, matrassen, meubelstoffen, vloerkleden, bedrijfspanden en eindschoonmaak bij verhuizing) en een tapijtreinigingspagina voor elk van 31 plaatsen rond Slough, van Reading tot West-Londen",
  "<t0>Páginas de serviços para SEO local</t0>: criei uma página para cada serviço (carpetes, sofás, colchões, estofados, tapetes, limpeza comercial e de fim de locação, entre outros) e uma página de limpeza de carpetes para cada uma das 31 cidades ao redor de Slough, de Reading até o oeste de Londres"),
"6d7ae7605196": (
  "<t0>Google-Suchanzeigen und Local Services Ads</t0>: eingerichtet und betreut, wobei die Suchkampagnen GTM-verknüpftes Conversion Tracking nutzen und auf lokale Suchbegriffe mit hoher Kaufabsicht ausgerichtet sind",
  "<t0>Annonces sur le Réseau de Recherche Google et Local Services Ads</t0> : mise en place et gestion, avec des campagnes de recherche reliées à GTM pour le suivi des conversions et ciblant des termes de recherche locaux à forte intention",
  "<t0>Anuncios de búsqueda de Google y Local Services Ads</t0>: configurados y gestionados, con campañas de búsqueda que usan seguimiento de conversiones conectado a GTM y se dirigen a términos de búsqueda locales con alta intención",
  "<t0>Annunci sulla Rete di ricerca Google e Local Services Ads</t0>: configurati e gestiti, con campagne di ricerca che usano un tracciamento delle conversioni collegato a GTM e puntano a termini di ricerca locali ad alta intenzione",
  "<t0>Google-zoekadvertenties en Local Services Ads</t0>: ingericht en beheerd, met zoekcampagnes die conversietracking via GTM gebruiken en gericht zijn op lokale zoektermen met hoge intentie",
  "<t0>Anúncios de pesquisa no Google e Local Services Ads</t0>: configurados e gerenciados, com campanhas de pesquisa que usam rastreamento de conversões ligado ao GTM e focam em termos de busca locais de alta intenção"),
"68f324cc7a97": (
  "Vom 3. Juli bis zum 24. November 2026 hat das Lead-System 203 Anfragen erfasst, und 59 davon wurden als Aufträge im Wert von £7.980 gebucht, im Schnitt £135 pro Auftrag. Die Zahlen umfassen alle Anfragequellen, nicht nur Anzeigen. Das Google Unternehmensprofil, das ich betreue, hat eine Bewertung von 5,0 aus 50 Rezensionen. Das Projekt läuft weiter.",
  "Entre le 3 juillet et le 24 novembre 2026, le système de suivi des demandes a enregistré 203 demandes, dont 59 sont devenues des interventions réservées d'une valeur de £7 980, soit £135 en moyenne par intervention. Ces chiffres couvrent toutes les sources de demandes, pas seulement les annonces. La fiche d'établissement Google que je gère affiche une note de 5,0 sur 50 avis. Le projet est en cours.",
  "Entre el 3 de julio y el 24 de noviembre de 2026, el sistema de contactos registró 203 consultas, y 59 de ellas se reservaron como trabajos por valor de £7.980, una media de £135 por trabajo. Las cifras incluyen todas las fuentes de consultas, no solo los anuncios. El Perfil de Empresa de Google que gestiono tiene una valoración de 5,0 con 50 reseñas. Es un proyecto en curso.",
  "Tra il 3 luglio e il 24 novembre 2026 il sistema di gestione delle richieste ha registrato 203 richieste, e 59 sono diventate lavori prenotati per un valore di £7.980, in media £135 a lavoro. I numeri comprendono tutte le fonti di richieste, non solo gli annunci. Il Profilo dell'attività su Google che curo ha una valutazione di 5,0 su 50 recensioni. Il progetto è in corso.",
  "Van 3 juli tot 24 november 2026 registreerde het leadsysteem 203 aanvragen, waarvan er 59 werden ingeboekt als klussen ter waarde van £7.980, gemiddeld £135 per klus. De cijfers omvatten alle bronnen van aanvragen, niet alleen advertenties. Het Google Bedrijfsprofiel dat ik beheer heeft een score van 5,0 uit 50 reviews. Dit is een lopend project.",
  "Entre 3 de julho e 24 de novembro de 2026, o sistema de contatos registrou 203 contatos, e 59 deles viraram serviços agendados no valor de £7.980, uma média de £135 por serviço. Os números incluem todas as origens de contato, não só os anúncios. O Perfil da Empresa no Google que eu cuido tem nota 5,0 com 50 avaliações. É um projeto em andamento."),
"3f819d46a966": (
  "Mr Expert ist ein laufendes Projekt. Vom 3. Juli bis zum 24. November 2026 hat sein Lead-System 203 Anfragen und 59 gebuchte Aufträge im Wert von £7.980 aus allen Quellen erfasst, aber eine Veränderung der Kosten pro Anfrage oder der Gebotsleistung allein durch Offline-Conversions nenne ich nicht. Dieser Artikel beschreibt, wie die Methode funktioniert und warum ich sie gebaut habe.",
  "Mr Expert est un projet en cours. Entre le 3 juillet et le 24 novembre 2026, son système de suivi des demandes a enregistré 203 demandes et 59 interventions réservées d'une valeur de £7 980, toutes sources confondues, mais je ne cite pas d'évolution du coût par lead ni des performances d'enchères due aux seules conversions hors ligne. Cet article décrit le fonctionnement de la méthode et pourquoi je l'ai construite.",
  "Mr Expert es un proyecto en curso. Entre el 3 de julio y el 24 de noviembre de 2026, su sistema de contactos registró 203 consultas y 59 trabajos reservados por valor de £7.980 de todas las fuentes, pero no doy cambios en el costo por lead ni en el rendimiento de las pujas atribuibles solo a las conversiones offline. Este artículo describe cómo funciona el método y por qué lo construí.",
  "Mr Expert è un progetto in corso. Tra il 3 luglio e il 24 novembre 2026 il suo sistema di gestione delle richieste ha registrato 203 richieste e 59 lavori prenotati per un valore di £7.980 da tutte le fonti, ma non cito variazioni del costo per contatto o del rendimento delle offerte dovute alle sole conversioni offline. Questo articolo descrive come funziona il metodo e perché l'ho costruito.",
  "Mr Expert is een lopend project. Van 3 juli tot 24 november 2026 registreerde het leadsysteem 203 aanvragen en 59 geboekte klussen ter waarde van £7.980 uit alle bronnen, maar ik noem geen verandering in kosten per lead of biedprestaties die alleen aan offline conversies toe te schrijven is. Dit artikel beschrijft hoe de methode werkt en waarom ik haar bouwde.",
  "A Mr Expert é um projeto em andamento. Entre 3 de julho e 24 de novembro de 2026, o sistema de contatos registrou 203 contatos e 59 serviços agendados no valor de £7.980, de todas as origens, mas não cito mudança no custo por lead nem no desempenho dos lances atribuída só às conversões offline. Este artigo descreve como o método funciona e por que eu o construí."),
"b6a5d19303e8": (
  "Mr Expert ist ein laufendes Projekt. Vom 3. Juli bis zum 24. November 2026 hat sein Lead-System 203 Anfragen aus allen Quellen erfasst, aber Ranking-Zahlen nenne ich nicht, weil sie sich von Suche zu Suche und von Ort zu Ort ändern. Dieser Artikel beschreibt die Struktur, die ich verwendet habe, und die Überlegungen dahinter.",
  "Mr Expert est un projet en cours. Entre le 3 juillet et le 24 novembre 2026, son système de suivi des demandes a enregistré 203 demandes, toutes sources confondues, mais je ne cite pas de positions, car elles changent d'une recherche à l'autre et d'un endroit à l'autre. Cet article décrit la structure utilisée et le raisonnement derrière.",
  "Mr Expert es un proyecto en curso. Entre el 3 de julio y el 24 de noviembre de 2026, su sistema de contactos registró 203 consultas de todas las fuentes, pero no doy cifras de posicionamiento, porque cambian de una búsqueda a otra y de un lugar a otro. Este artículo describe la estructura que usé y el razonamiento detrás.",
  "Mr Expert è un progetto in corso. Tra il 3 luglio e il 24 novembre 2026 il suo sistema di gestione delle richieste ha registrato 203 richieste da tutte le fonti, ma non cito posizionamenti, perché cambiano da una ricerca all'altra e da un luogo all'altro. Questo articolo descrive la struttura che ho usato e il ragionamento dietro.",
  "Mr Expert is een lopend project. Van 3 juli tot 24 november 2026 registreerde het leadsysteem 203 aanvragen uit alle bronnen, maar ik noem geen positiecijfers, omdat die per zoekopdracht en per plaats verschillen. Dit artikel beschrijft de structuur die ik gebruikte en de redenering erachter.",
  "A Mr Expert é um projeto em andamento. Entre 3 de julho e 24 de novembro de 2026, o sistema de contatos registrou 203 contatos de todas as origens, mas não cito números de posicionamento, porque eles mudam de uma busca para outra e de um lugar para outro. Este artigo descreve a estrutura que usei e o raciocínio por trás dela."),
"9f61ebd1eca2": (
  "Marketing für Heizung und Klima: Google Ads für Fachbetriebe | Kamran Arshad",
  "Marketing chauffage et climatisation : Google Ads pour artisans | Kamran Arshad",
  "Marketing para climatización: Google Ads para instaladores | Kamran Arshad",
  "Marketing per la climatizzazione: Google Ads per installatori | Kamran Arshad",
  "Marketing voor klimaat en verwarming: Google Ads voor installateurs | Kamran Arshad",
  "Marketing para ar-condicionado e climatização: Google Ads | Kamran Arshad"),
"377833a6551f": (
  "Kaum online. Kein Tracking. Keine Anzeigen. Neustart in einem umkämpften Markt in Großbritannien.",
  "Presque absent en ligne. Pas de suivi. Pas de publicité. Repartir de zéro, sur un marché britannique concurrentiel.",
  "Apenas online. Sin seguimiento. Sin anuncios. Empezar de cero en un mercado británico competitivo.",
  "Quasi assente online. Nessun tracciamento. Nessun annuncio. Ripartire da zero in un mercato britannico competitivo.",
  "Nauwelijks online. Geen tracking. Geen advertenties. Opnieuw beginnen in een competitieve Britse markt.",
  "Quase sem presença online. Sem rastreamento. Sem anúncios. Começar do zero num mercado britânico competitivo."),
"fd3408235717": tuple("<t0>Kamran Arshad</t0><t1>%s <t2>%s</t2></t1>" % x for x in [
  ("Aktualisiert am", "29. Nov. 2026"), ("Mis à jour le", "29 nov. 2026"), ("Actualizado el", "29 nov. 2026"),
  ("Aggiornato il", "29 nov 2026"), ("Bijgewerkt op", "29 nov 2026"), ("Atualizado em", "29 nov 2026")]),
"6eca6ca6b78c": ("Ich prüfe jedes Conversion-Ereignis in 15 Minuten, kostenlos.", "Je vérifie chaque événement de conversion en 15 minutes, gratuitement.",
  "Reviso cada evento de conversión en 15 minutos, gratis.", "Controllo ogni evento di conversione in 15 minuti, gratis.",
  "Ik controleer elke conversiegebeurtenis in 15 minuten, gratis.", "Verifico cada evento de conversão em 15 minutos, de graça."),
"44bdf9095bfc": ("Google-Bewertung, 50 Rezensionen", "Note Google, 50 avis", "Valoración en Google, 50 reseñas",
  "Valutazione Google, 50 recensioni", "Google-score, 50 reviews", "Nota no Google, 50 avaliações"),
"b8bd36bfe09b": ("3. Juli bis 24. November 2026. Alle Anfragequellen, nicht nur Anzeigen.",
  "Du 3 juillet au 24 novembre 2026. Toutes les sources de demandes, pas seulement les annonces.",
  "Del 3 de julio al 24 de noviembre de 2026. Todas las fuentes de consultas, no solo los anuncios.",
  "Dal 3 luglio al 24 novembre 2026. Tutte le fonti di richieste, non solo gli annunci.",
  "3 juli tot 24 november 2026. Alle bronnen van aanvragen, niet alleen advertenties.",
  "De 3 de julho a 24 de novembro de 2026. Todas as origens de contato, não só os anúncios."),
"3c75d0485107": ("59 gebuchte Aufträge", "59 interventions réservées", "59 trabajos reservados", "59 lavori prenotati",
  "59 geboekte klussen", "59 serviços agendados"),
}
# English changed only by an appended sentence: old translation + new sentence
APPEND = {"71934d5b6b31": ("5da32ac34b4e", (
  " Nach dem Audit sage ich Ihnen ehrlich, was in Ihrer Region realistisch ist.",
  " Après l'audit, je vous dirai honnêtement ce qui est réaliste dans votre secteur.",
  " Después de la auditoría te diré con sinceridad qué es realista en tu zona.",
  " Dopo l'audit Le dirò onestamente cosa è realistico nella Sua zona.",
  " Na de audit vertel ik u eerlijk wat realistisch is in uw regio.",
  " Depois da auditoria, digo com sinceridade o que é realista na sua região."))}
# English unchanged in meaning: reuse the old translation with a small edit
REUSE = {
  "37c395baee27": ("old_en", "Med Spa Marketing: Google and Meta Ads, Within the Rules | Kamran Arshad", None),
  "02941cf34a94": ("old_en", "<t0>Google Business Profile (GMB)</t0>: set up and optimised the listing so the business shows up properly in local/Maps search, alongside the website itself", lambda t, l: t.replace(" (GMB)", "")),
  "b51e9c233bf0": ("old_en", "Once the tracking stack, GMB, Search Console and LeadBridge were all live, the data itself was still scattered across five different platforms. So I built a single client-facing dashboard that pulls it all into one place: <t0>Google Ads performance</t0>, <t1>Search Console</t1> (impressions, clicks, indexing status), <t2>Google Business Profile</t2> activity, <t3>LeadBridge</t3> job/revenue data, and <t4>Microsoft Clarity</t4> behaviour insights, all in one view.",
                   lambda t, l: t.replace("trackingstack, GMB,", "trackingstack, het Google Bedrijfsprofiel,").replace("o GMB,", "o Perfil da Empresa no Google,")),
  "bf6003b5c30f": ("old_en", "<t0>🧴</t0> <t1>No dashboard screenshots were kept for this project, the store is no longer live.</t1>",
                   lambda t, l: re.sub(r"^<t0>🧴</t0> <t1>(.*)</t1>$", r"<t0>\1</t0>", t)),
}
# Field Notes -> Guides, per language (longest first), then grammar agreement fixes
SWAP = {
 "de": [("Praxisnotizen", "Ratgeber")],
 "fr": [("Notes de terrain associées", "Guides associés"), ("Notes de terrain", "Guides"), ("notes de terrain", "guides"),
        ("Écrites à partir", "Écrits à partir"), ("écrites à partir", "écrits à partir")],
 "es": [("Notas de campo", "Guías"), ("notas de campo", "guías")],
 "it": [("Note sul campo", "Guide"), ("note sul campo", "guide")],
 "nl": [("Praktijknotities", "Gidsen"), ("praktijknotities", "gidsen")],
 "pt": [("Notas de campo relacionadas", "Guias relacionados"), ("Minhas notas de campo", "Meus guias"), ("Notas de campo", "Guias"),
        ("notas de campo", "guias"), ("Escritas a partir", "Escritos a partir"), ("escritas a partir", "escritos a partir")],
}
OLD_TERM = {"de": "Praxisnotizen", "fr": "otes de terrain", "es": "otas de campo", "it": "ote sul campo", "nl": "raktijknotities", "pt": "otas de campo"}
def en_back(e):
    for a, b in [("Related guides", "Related field notes"), ("My guides cover", "My field notes cover"),
                 ("Guides on broken", "Field notes on broken"), ("Guides", "Field Notes")]:
        e = e.replace(a, b)
    return e

if __name__ == "__main__":
    segs = json.load(open(os.path.join(HERE, "segments.json"), encoding="utf-8"))
    tr = {l: json.load(open(os.path.join(HERE, l + ".json"), encoding="utf-8")) for l in LANGS}
    out = {l: {} for l in LANGS}
    missing = [k for k in segs if k not in tr["de"]]
    for k in missing:
        en = segs[k]["en"]
        if k in MANUAL:
            for i, l in enumerate(LANGS): out[l][k] = MANUAL[k][i]
        elif k in APPEND:
            ok, add = APPEND[k]
            for i, l in enumerate(LANGS): out[l][k] = tr[l][ok] + add[i]
        elif k in REUSE:
            _, old_en, fn = REUSE[k]; ok = i18n.sid(old_en)
            for l in LANGS: out[l][k] = fn(tr[l][ok], l) if fn else tr[l][ok]
        elif "uides" in en and i18n.sid(en_back(en)) in tr["de"]:
            ok = i18n.sid(en_back(en))
            for l in LANGS:
                t = tr[l][ok]
                for a, b in SWAP[l]: t = t.replace(a, b)
                assert OLD_TERM[l] not in t, (l, k, t)
                assert t != tr[l][ok], (l, k)
                out[l][k] = t
        else:
            sys.exit("no translation rule for %s: %s" % (k, en))
    for l in LANGS:
        for k, t in out[l].items():
            ph = sorted(re.findall(r"</?t\d+/?>", segs[k]["en"]))
            assert sorted(re.findall(r"</?t\d+/?>", t)) == ph, (l, k, t)
        with open(os.path.join(HERE, "chunks", "%s-32.tsv" % l), "w", encoding="utf-8", newline="\n") as f:
            for k in missing: f.write("%s\t%s\n" % (k, out[l][k]))
    print("wrote", len(missing), "segments x", len(LANGS))
