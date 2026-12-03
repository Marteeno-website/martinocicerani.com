"""Contenuti del sito (IT/EN). Modifica qui testi e progetti, poi: python3 tools/build.py"""

SITE = "https://www.martinocicerani.com"
EMAIL = "martino.cicerani@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/martino-cicerani-238926b5/"
GITHUB = "https://github.com/Cartesio89"
GH = "https://github.com/Cartesio89/"

CATS = {
    "it": {"feat": "In evidenza", "all": "Tutti", "siti": "Siti", "app": "App", "giochi": "Giochi", "tool": "Estensioni e tool", "marketing": "Marketing"},
    "en": {"feat": "Featured", "all": "All", "siti": "Websites", "app": "Apps", "giochi": "Games", "tool": "Extensions & tools", "marketing": "Marketing"},
}
# ordine delle categorie nel menu Progetti e nella mappa
CAT_ORDER = ["siti", "app", "giochi", "tool", "marketing"]
# progetti collegati anche a un'altra categoria (doppio percorso nella mappa e nei filtri)
ALSO = {"Il Capodanno di Nainggolan": ["giochi"]}

# (categoria, url o None, stack, in evidenza per: "c"=cliente "r"=recruiter, {it: (titolo, descrizione, stato, cta), en: (...)})
PROJECTS = [
    ("siti", "https://ilcapodannodinainggolan.com/?guest&lang={lang}", "Supabase · GitHub Pages · PWA", "crt", {
        "it": ("Il Capodanno di Nainggolan", "Web app full-stack per una lega di calcio amatoriale (circa 60 giocatori): classifiche, voti reciproci, statistiche e fantacalcio interno. Ruoli presidente, giocatore e ospite.", "In uso", "Entra come ospite"),
        "en": ("Il Capodanno di Nainggolan", "Full-stack web app for an amateur football league (about 60 players): standings, peer ratings, stats and an in-house fantasy league. President, player and guest roles.", "Live", "Enter as guest")}),
    ("siti", "https://holidayhouse-terrazzagalba.com/", "HTML/CSS/JS · Netlify · JSON-LD", "crt", {
        "it": ("Terrazza Galba", "Sito bilingue della casa vacanze che gestisco a Terracina: galleria, recensioni, mappa, SEO con dati strutturati e Search Console.", "Online", "Vedi il sito"),
        "en": ("Terrazza Galba", "Bilingual website for the holiday home I manage in Terracina: gallery, reviews, map, SEO with structured data and Search Console.", "Live", "Visit the site")}),
    ("siti", "https://holidayhouse-terrazzagalba.com/guida-ospiti", "HTML/JS · Netlify", "ct", {
        "it": ("Guida ospiti Terrazza Galba", "Sito/app per gli ospiti: wifi, raccolta differenziata, check-out, guida della casa e della città.", "Online", "Apri la guida"),
        "en": ("Terrazza Galba guest guide", "Site/app for guests: wifi, recycling, check-out, house and city guide.", "Live", "Open the guide")}),
    ("tool", "https://job-application-assistant-v2.netlify.app/", "Netlify Functions · Claude API · Chrome", "rt", {
        "it": ("Job Application Assistant", "Estrazione degli annunci, tracciamento candidature, CV su misura da 19+ template ed estensione Chrome per LinkedIn. Circa 2.700 righe.", "Online", "Apri"),
        "en": ("Job Application Assistant", "Job post extraction, application tracking, tailored CVs from 19+ templates and a Chrome extension for LinkedIn. About 2,700 lines.", "Live", "Open")}),
    ("tool", "https://cartesio89.github.io/traq-av/", "Audit framework · GEO", "cr", {
        "it": ("TRAQ+AV", "Audit SEO e GEO in cinque pilastri (Trust, Relevancy, Access, Quality, AI Visibility) con punteggio pesato e metriche su AI Overview, ChatGPT e Perplexity.", "In sviluppo", "Apri"),
        "en": ("TRAQ+AV", "SEO and GEO audit across five pillars (Trust, Relevancy, Access, Quality, AI Visibility) with a weighted score and metrics on AI Overviews, ChatGPT and Perplexity.", "In development", "Open")}),
    ("app", GH + "Agent-patterns-pubblicazione-automatica", "Python · Claude API", "ct", {
        "it": ("Agente personal branding", "Raccoglie news tech da YouTube e prepara post per LinkedIn, Instagram, TikTok e newsletter, con approvazione umana prima della pubblicazione.", "In sviluppo", "Vedi il codice"),
        "en": ("Personal branding agent", "Collects tech news from YouTube and drafts posts for LinkedIn, Instagram, TikTok and a newsletter, with human approval before publishing.", "In development", "See the code")}),
    ("app", None, "Python · RAG · VPS · Telegram", "t", {
        "it": ("AI Clone", "Clone conversazionale e agente autonomo su VPS: budget giornaliero, kill switch e approvazione umana via Telegram per ogni azione sensibile.", "In sviluppo", ""),
        "en": ("AI Clone", "Conversational clone and autonomous agent on a VPS: daily budget, kill switch and human approval via Telegram for every sensitive action.", "In development", "")}),
    ("app", None, "Voiceflow · Claude API", "t", {
        "it": ("Assistente personale Voiceflow", "Assistente conversazionale evoluto da un custom GPT, con test utenti, GDPR e ipotesi di prezzo.", "Prototipo", ""),
        "en": ("Voiceflow personal assistant", "Conversational assistant evolved from a custom GPT, with user tests, GDPR and pricing hypotheses.", "Prototype", "")}),
    ("app", "https://cartesio89.github.io/Moneymanager-demo/", "IndexedDB · Supabase RLS", "crt", {
        "it": ("Money Track", "Gestione delle spese personali arrivata alla versione 6.3: archivio locale e sincronizzazione cloud con sicurezza a livello di riga.", "Demo ospite", "Prova la demo"),
        "en": ("Money Track", "Personal finance tracker now at version 6.3: local storage and cloud sync with row-level security.", "Public demo", "Try the demo")}),
    ("app", "https://cartesio89.github.io/documenti-casa-demo/", "PWA · Service Worker", "ct", {
        "it": ("Doc manager", "Bollette, rate, multe, garanzie e lavori di casa in un archivio con scadenze: funziona offline, si installa sul telefono. Demo con dati fittizi.", "Demo ospite", "Prova la demo"),
        "en": ("Doc manager", "Bills, instalments, fines, warranties and home works in one archive with due dates: works offline, installs on the phone. Demo with fictional data.", "Demo", "Try the demo")}),
    ("app", "https://cartesio89.github.io/lista-personale-demo/", "PWA · GitHub API", "rt", {
        "it": ("To do list app", "Attività, scadenze, viaggi e collezioni in un'unica app installabile sul telefono: codice pubblico, dati in un repository privato, costo zero.", "Demo ospite", "Prova la demo"),
        "en": ("To do list app", "Tasks, deadlines, trips and collections in one app installable on the phone: public code, data in a private repository, zero cost.", "Public demo", "Try the demo")}),
    ("tool", "https://image-resizer-mrmarteeno.netlify.app/", "React · Tailwind · Canvas", "crt", {
        "it": ("Image Resizer", "Adatta i creativi ai formati delle piattaforme sotto i 500 KB, tutto nel browser.", "Online", "Apri"),
        "en": ("Image Resizer", "Fits creatives to platform formats under 500 KB, entirely in the browser.", "Live", "Open")}),
    ("tool", "https://cartesio89.github.io/qr-generator/", "HTML/JS", "ct", {
        "it": ("QR Code Generator", "Genera QR code per link, testo e contatti con un'icona personalizzata al centro, tutto nel browser.", "Online", "Apri"),
        "en": ("QR Code Generator", "Generates QR codes for links, text and contacts with a custom icon in the centre, entirely in the browser.", "Live", "Open")}),
    ("giochi", "https://cartesio89.github.io/curva-del-faro/", "Three.js · Supabase", "crt", {
        "it": ("Curva del Faro", "Gioco di guida 3D nel browser: strada infinita, auto sbloccabili, classifica per pista.", "Giocabile", "Gioca"),
        "en": ("Curva del Faro", "3D browser driving game: endless road, unlockable cars, per-track leaderboard.", "Playable", "Play")}),
    ("giochi", "https://cartesio89.github.io/re-della-gabbia/", "Three.js · Supabase", "t", {
        "it": ("Re della Gabbia", "Calcio 3vs3 in gabbia con trick a combo, crescita dei giocatori e sfide tra amici.", "In sviluppo", "Prova la beta"),
        "en": ("Re della Gabbia", "3v3 cage football with combo tricks, player progression and challenges between friends.", "In development", "Try the beta")}),
    ("giochi", "https://cartesio89.github.io/Klondike-rush-Boradgame-demo/", "HTML · Monte Carlo", "t", {
        "it": ("Klondike Rush", "Gioco da tavolo bilanciato con una simulazione Monte Carlo invece che a intuito. Demo digitale.", "Demo", "Apri la demo"),
        "en": ("Klondike Rush", "Board game balanced with a Monte Carlo simulation rather than by gut feeling. Digital demo.", "Demo", "Open the demo")}),
    ("giochi", "https://claude.ai/artifact/44UiFELieP9mqxebfAVstt", "Gioco di carte · test digitale", "t", {
        "it": ("Exfil Point", "Gioco di carte cooperativo da 2-5 giocatori: soldati in fuga verso il punto di estrazione, storie sempre diverse. Versione digitale per testarlo prima del tavolo; richiede login Claude.", "Prototipo", "Prova il test digitale"),
        "en": ("Exfil Point", "Cooperative card game for 2-5 players: soldiers racing to the extraction point, a different story every time. Digital version to playtest it before the table; requires a Claude login.", "Prototype", "Try the digital test")}),
    ("giochi", "https://cartesio89.github.io/rexy-dinosauro/", "HTML/JS · GitHub Pages", "t", {
        "it": ("Tamagotchi", "Rexy, un dinosauro da accudire: fame, gioia, energia, igiene e studio, tre minigiochi, negozio, traguardi e classifica mondiale con accesso tramite nome e PIN.", "Online", "Gioca"),
        "en": ("Tamagotchi", "Rexy, a dinosaur to look after: hunger, joy, energy, hygiene and study, three mini-games, a shop, achievements and a world leaderboard with name-and-PIN login.", "Live", "Play")}),
    ("tool", GH + "robot-car-pad", "Arduino · Web Bluetooth", "t", {
        "it": ("Robot Car Pad", "Telecomando web via Bluetooth per un robot Arduino: joystick, radar a ultrasuoni e nove modalità, tra cui evita ostacoli, segui la linea e parcheggio.", "Funzionante", "Vedi il codice"),
        "en": ("Robot Car Pad", "Web remote over Bluetooth for an Arduino robot: joystick, ultrasonic radar and nine modes, including obstacle avoidance, line following and parking.", "Working", "See the code")}),
    ("marketing", "https://cartesio89.github.io/piani-comunicazione/patarock/", "Social campaign · PDF · 21 slides", "cr", {
        "it": ("Patarock: campagna Marketing", "Proposta di campagna social per la Gen Z (Skuola.net per Patarock): obiettivi, KPI, due concept, social menu, timeline organica e paid, budget. Esercizio personale.", "Online", "Apri"),
        "en": ("Patarock: marketing campaign", "Gen Z social campaign proposal (Skuola.net for Patarock): objectives, KPIs, two concepts, social menu, organic and paid timeline, budget. Personal exercise.", "Live", "Open")}),
    ("marketing", "https://cartesio89.github.io/piani-comunicazione/slamp/", "Communication plan · PDF · 17 slides", "cr", {
        "it": ("Slamp: proposta Marketing & communication", "Piano di comunicazione per la collezione Fiorella: prodotto e competitor, SWOT, target e personas, strategia online e offline, calendario editoriale, KPI e budget. Esercizio personale.", "Online", "Apri"),
        "en": ("Slamp: marketing & communication proposal", "Communication plan for the Fiorella collection: product and competitors, SWOT, target and personas, online and offline strategy, editorial calendar, KPIs and budget. Personal exercise.", "Live", "Open")}),
]

# Esperienze dal CV
EXPERIENCE = {
 "it": [
  ("Digital Consultant", "UM Italia", "ago 2021 – oggi", "Strategie annuali e piani di lancio per brand automotive, fashion e medicali; media planning e budget; negoziazione; report di performance per clienti locali e internazionali."),
  ("Property Manager", "Terrazza Galba, Terracina", "apr 2024 – oggi", "Gestione a 360° di una struttura turistica: accoglienza, piattaforme OTA, sito web, social, manutenzione."),
  ("Digital Media Planner, SEO & Social Specialist", "Mediacom Italia", "mag 2018 – mag 2021", "Campagne digitali, KPI e ottimizzazione del budget per Sony PlayStation; SEO e biddable."),
  ("Digital Media Planner", "Wavemaker Italia", "mag 2017 – mag 2018", "Campagne multicanale, ottimizzazione media, report."),
  ("Product Manager & Marketing Specialist", "Numerosette.eu", "ott 2015 – ott 2016", "Copywriting, partnership, comunicati stampa."),
  ("Sales Account & Event Planner", "Euromeeting Group", "apr – dic 2012", "Trattative per spazi fieristici, eventi (Fiera del Levante 2012)."),
 ],
 "en": [
  ("Digital Consultant", "UM Italia", "Aug 2021 – present", "Annual strategies and launch plans for automotive, fashion and healthcare brands; media planning and budget; negotiation; performance reporting for local and international clients."),
  ("Property Manager", "Terrazza Galba, Terracina", "Apr 2024 – present", "End-to-end management of a holiday property: guest relations, OTA platforms, website, social media, maintenance."),
  ("Digital Media Planner, SEO & Social Specialist", "Mediacom Italia", "May 2018 – May 2021", "Digital campaigns, KPIs and budget optimisation for Sony PlayStation; SEO and biddable."),
  ("Digital Media Planner", "Wavemaker Italia", "May 2017 – May 2018", "Multi-channel campaigns, media optimisation, reporting."),
  ("Product Manager & Marketing Specialist", "Numerosette.eu", "Oct 2015 – Oct 2016", "Copywriting, partnerships, press releases."),
  ("Sales Account & Event Planner", "Euromeeting Group", "Apr – Dec 2012", "Negotiations for exhibition spaces, events (Fiera del Levante 2012)."),
 ],
}
EDUCATION = {
 "it": [("Master in Comunicazione, Marketing & Digital Strategy", "24Ore Business School", "2016 – 2017"),
        ("Laurea Magistrale in Psicologia del Marketing e della Comunicazione", "Sapienza Università di Roma", "2012 – 2015")],
 "en": [("Master in Communication, Marketing & Digital Strategy", "24Ore Business School", "2016 – 2017"),
        ("MSc in Marketing and Communication Psychology", "Sapienza University of Rome", "2012 – 2015")],
}

T = {
 "it": {
  "lang": "it", "root": "/", "cv": "/cv/", "privacy": "/privacy/", "cookie": "/cookie/", "thanks": "/grazie/",
  "title": "Martino Cicerani — Digital Consultant, web app, siti e automazioni AI",
  "desc": "Martino Cicerani, Digital Consultant: web app, siti e automazioni AI sviluppati guidando modelli IA end-to-end. Portfolio, servizi, CV e contatti.",
  "skip": "Vai al contenuto", "badge": "Sito in allestimento",
  "nav": [("#casi", "Progetti", "crt"), ("#servizi", "Servizi", "ct"), ("#metodo", "Come lavoro", "c"), ("#faq", "FAQ", "c"), ("#profilo", "Profilo", "rt"), ("#contatti", "Contatti", "crt")],
  "view_label": "Vista", "views": [("c", "Cliente"), ("r", "Recruiter"), ("t", "Tutto")],
  "cta": "Contattami",
  # gate
  "gate_h": "Ciao, sono Martino. Cosa ti porta qui?",
  "gate_p": "Scegli e il sito si adatta. Puoi cambiare vista quando vuoi dal menu in alto.",
  "gate": [("c", "Cerco un prodotto o un servizio digitale", "Siti, web app, automazioni"),
           ("r", "Sono un recruiter", "Profilo, CV e progetti"),
           ("t", "Sono curioso, mostrami tutto", "Progetti, giochi, esperimenti")],
  "gate_skip": "Salta",
  # hero per vista
  "hero": {
   "c": ("Siti · Web app · Automazioni AI", "Il tuo sito o la tua web app, su misura e pronti per Google.",
         "Progetto e realizzo siti bilingue, web app con area riservata e automazioni AI. Hosting a costi minimi, SEO con dati strutturati, e un link funzionante da provare prima di decidere.",
         ("#servizi", "Vedi i servizi"), ("#progetti", "Guarda i lavori")),
   "r": ("Digital Consultant · Marketing · AI", "Digital Consultant che costruisce strumenti con l'AI.",
         "Digital Consultant in UM Italia, prima in Mediacom e Wavemaker: strategia, media planning, SEO e reporting. In parallelo sviluppo web app e automazioni guidando modelli IA end-to-end.",
         ("/cv/", "Vedi il CV"), ("#progetti", "Vedi i progetti")),
   "t": ("Sistemi AI · Web app · Giochi · Marketing", "Consulenza per campagne marketing, costruzione di siti, app e applicativi software, tutto in un unico posto.",
         "Sono Martino Cicerani e lavoro nel digital marketing. Mi piace partire da problemi reali o idee originali e trovare soluzioni concrete, dirette e funzionanti.",
         ("#progetti", "Vedi i progetti"), ("#contatti", "Scrivimi")),
  },
  "stats": [("21", "progetti in portfolio"), ("10+", "anni nel digital marketing"), ("60", "utenti reali sull'app calcetto")],
  "stack": "Stack che uso",
  "port_eyebrow": "Portfolio", "port_h": "Progetti",
  "port_intro": "Selezione di progetti sviluppati in autonomia guidando modelli IA end-to-end.",
  "notes": ("https://cartesio89.github.io/note-cv/it.html", "Note e commenti"),
  "swipe": "Scorri per vedere gli altri",
  "github": "Tutto il codice su GitHub",
  "srv_eyebrow": "Servizi", "srv_h": "Il tuo sito, fatto da chi li costruisce davvero.",
  "srv_p": "Siti veloci, bilingue, ottimizzati per Google, con costi di hosting minimi. Tu mi dai i contenuti, io consegno un link funzionante.",
  "srv_note": "I servizi a pagamento partiranno con l'apertura della Partita IVA. Puoi già scrivermi per un primo confronto, senza impegno.",
  "packs": [
   ("Sito vetrina", ["Fino a 5 sezioni", "Bilingue IT/EN", "SEO base e Google Maps", "Form contatti e WhatsApp"]),
   ("Web app su misura", ["Login e area riservata", "Database con sicurezza per riga", "Classifiche, prenotazioni, gestionali", "Pannello admin"]),
   ("Automazione AI", ["Agenti per contenuti social", "Email e documenti automatici", "Approvazione umana sempre", "Costi API sotto controllo"])],
  "price": "Su preventivo",
  "case_label": "Case study · la casa vacanze che gestisco", "case_h": "Terrazza Galba — Terracina",
  "case_p": "Sito bilingue con galleria, recensioni, mappa, contatto WhatsApp e Airbnb, più una guida digitale per gli ospiti. SEO on-page con dati strutturati, sitemap e Search Console; contenuti separati dal codice; 29 immagini ottimizzate.",
  "case_links": ("Vedi il sito", "Ne voglio uno così"),
  "prof_eyebrow": "Per recruiter", "prof_h": "Il profilo in 30 secondi",
  "prof_p": "Digital Consultant con esperienza in strategia, media planning, gestione budget e account su clienti automotive, fashion, medicali e gaming. Uso l'AI per costruire strumenti reali: definisco requisiti e regole, testo, correggo e itero. Non scrivo il codice a mano, e lo dico apertamente.",
  "prof_btn": ("Vedi il CV", "LinkedIn"),
  "exp_h": "Esperienza", "edu_h": "Formazione",
  "skills_h": "Competenze",
  "skills": ["Digital marketing strategy", "Media planning e budget", "SEO e biddable", "Performance reporting", "Account management", "Prompt engineering", "Agenti AI e automazioni", "PWA e privacy by design", "GEO / AI search"],
  "langs_h": "Lingue", "langs_v": "Italiano madrelingua · Inglese fluente",
  "art_eyebrow": "Articoli", "art_h": "News tech e AI",
  "art_p": "In arrivo: una selezione di notizie su AI e strumenti digitali, pubblicata qui e su LinkedIn ogni 2-3 giorni.",
  "art_empty": "Primi articoli in preparazione.",
  "oltre_eyebrow": "A 360 gradi", "oltre_h": "Oltre il codice",
  "oltre": [("Calcetto", "Co-presidente di un gruppo di circa 60 giocatori. L'app che usiamo l'ho costruita io."),
            ("Giochi da tavolo", "Ne progetto di miei e li bilancio con le simulazioni. Gioco a Magic: Commander."),
            ("Maker", "Programmo un robot Arduino guidato dal telefono via Bluetooth."),
            ("Casa vacanze", "Gestisco Terrazza Galba a Terracina: sito, guida ospiti e recensioni.")],
  "ct_h": "Parliamone.", "ct_p": "Scrivimi qui o su LinkedIn.",
  "ct_reason": "Ti contatto per", "reasons": [("sito", "Un sito o una web app"), ("ai", "Un'automazione AI"), ("lavoro", "Un'opportunità di lavoro"), ("altro", "Altro")],
  "f_name": "Nome", "f_email": "Email", "f_msg": "Messaggio", "f_send": "Invia",
  "f_privacy": ("Uso i tuoi dati solo per risponderti. Dettagli nell'", "informativa privacy", "."),
  "foot": "© 2026 Martino Cicerani · Partita IVA in arrivo",
  "foot_links": [("/privacy/", "Privacy"), ("/cookie/", "Cookie")],
  "thanks_h": "Messaggio inviato", "thanks_p": "Grazie, ti rispondo il prima possibile.", "back": "Torna al sito",
  # CV page
  "cv_title": "CV — Martino Cicerani", "cv_desc": "Curriculum di Martino Cicerani, Digital Consultant & Marketing Specialist. Scarica il PDF in italiano o in inglese.",
  "cv_role": "Digital Consultant & Marketing Specialist",
  "cv_dl": [("/cv/Martino-Cicerani-CV-IT.pdf", "Scarica CV (PDF, italiano)"), ("/cv/Martino-Cicerani-CV-EN.pdf", "Download CV (PDF, English)")],
  "cv_profile_h": "Profilo",
  "cv_portfolio": "Vedi i progetti nel portfolio",
 },
 "en": {
  "lang": "en", "root": "/en/", "cv": "/en/cv/", "privacy": "/en/privacy/", "cookie": "/en/cookies/", "thanks": "/en/thanks/",
  "title": "Martino Cicerani — Digital Consultant, web apps, websites and AI automation",
  "desc": "Martino Cicerani, Digital Consultant: web apps, websites and AI automation built by guiding AI models end-to-end. Portfolio, services, CV and contact.",
  "skip": "Skip to content", "badge": "Under construction",
  "nav": [("#casi", "Projects", "crt"), ("#servizi", "Services", "ct"), ("#metodo", "How I work", "c"), ("#faq", "FAQ", "c"), ("#profilo", "Profile", "rt"), ("#contatti", "Contact", "crt")],
  "view_label": "View", "views": [("c", "Client"), ("r", "Recruiter"), ("t", "Everything")],
  "cta": "Get in touch",
  "gate_h": "Hi, I'm Martino. What brings you here?",
  "gate_p": "Pick one and the site adapts. You can switch view any time from the top menu.",
  "gate": [("c", "I'm looking for a digital product or service", "Websites, web apps, automation"),
           ("r", "I'm a recruiter", "Profile, CV and projects"),
           ("t", "I'm curious, show me everything", "Projects, games, experiments")],
  "gate_skip": "Skip",
  "hero": {
   "c": ("Websites · Web apps · AI automation", "Your website or web app, tailor-made and ready for Google.",
         "I design and build bilingual websites, web apps with private areas and AI automation. Minimal hosting costs, SEO with structured data, and a working link to try before you decide.",
         ("#servizi", "See services"), ("#progetti", "See the work")),
   "r": ("Digital Consultant · Marketing · AI", "A Digital Consultant who builds tools with AI.",
         "Digital Consultant at UM Italia, previously Mediacom and Wavemaker: strategy, media planning, SEO and reporting. Alongside, I build web apps and automation by guiding AI models end-to-end.",
         ("/en/cv/", "See my CV"), ("#progetti", "See projects")),
   "t": ("AI systems · Web apps · Games · Marketing", "Marketing campaign consulting, websites, apps and software tools, all in one place.",
         "I'm Martino Cicerani and I work in digital marketing. I like to start from real problems or original ideas and find solutions that are concrete, direct and working.",
         ("#progetti", "See projects"), ("#contatti", "Write to me")),
  },
  "stats": [("21", "projects in the portfolio"), ("10+", "years in digital marketing"), ("60", "real users on the football app")],
  "stack": "Stack I use",
  "port_eyebrow": "Portfolio", "port_h": "Projects",
  "port_intro": "Selection of projects developed independently by guiding AI models end-to-end.",
  "notes": ("https://cartesio89.github.io/note-cv/en.html", "Additional notes"),
  "swipe": "Swipe to see more",
  "github": "All the code on GitHub",
  "srv_eyebrow": "Services", "srv_h": "Your website, built by someone who actually builds them.",
  "srv_p": "Fast, bilingual, Google-ready websites with minimal hosting costs. You give me the content, I deliver a working link.",
  "srv_note": "Paid services will start once my Italian VAT registration is open. You can already write to me for a no-obligation first chat.",
  "packs": [
   ("Showcase website", ["Up to 5 sections", "Bilingual IT/EN", "Basic SEO and Google Maps", "Contact form and WhatsApp"]),
   ("Custom web app", ["Login and private area", "Database with row-level security", "Rankings, bookings, management tools", "Admin panel"]),
   ("AI automation", ["Agents for social content", "Automated emails and documents", "Always a human approval step", "API costs under control"])],
  "price": "On quote",
  "case_label": "Case study · the holiday home I manage", "case_h": "Terrazza Galba — Terracina",
  "case_p": "Bilingual website with gallery, reviews, map, WhatsApp and Airbnb contact, plus a digital guest guide. On-page SEO with structured data, sitemap and Search Console; content separated from code; 29 optimised images.",
  "case_links": ("Visit the site", "I want one like this"),
  "prof_eyebrow": "For recruiters", "prof_h": "My profile in 30 seconds",
  "prof_p": "Digital Consultant with experience in strategy, media planning, budget and account management for automotive, fashion, healthcare and gaming clients. I use AI to build real tools: I set requirements and rules, test, fix and iterate. I don't write the code by hand, and I say so openly.",
  "prof_btn": ("See my CV", "LinkedIn"),
  "exp_h": "Experience", "edu_h": "Education",
  "skills_h": "Skills",
  "skills": ["Digital marketing strategy", "Media planning and budget", "SEO and biddable", "Performance reporting", "Account management", "Prompt engineering", "AI agents and automation", "PWA and privacy by design", "GEO / AI search"],
  "langs_h": "Languages", "langs_v": "Italian native · English fluent",
  "art_eyebrow": "Articles", "art_h": "Tech and AI news",
  "art_p": "Coming soon: a selection of news on AI and digital tools, published here and on LinkedIn every 2-3 days.",
  "art_empty": "First articles in the works.",
  "oltre_eyebrow": "The full picture", "oltre_h": "Beyond code",
  "oltre": [("Football", "Co-president of a group of about 60 players. I built the app we use."),
            ("Board games", "I design my own and balance them with simulations. I play Magic: Commander."),
            ("Maker", "I program an Arduino robot driven from my phone over Bluetooth."),
            ("Holiday home", "I manage Terrazza Galba in Terracina: website, guest guide and reviews.")],
  "ct_h": "Let's talk.", "ct_p": "Write to me here or on LinkedIn.",
  "ct_reason": "I'm getting in touch about", "reasons": [("sito", "A website or web app"), ("ai", "An AI automation"), ("lavoro", "A job opportunity"), ("altro", "Something else")],
  "f_name": "Name", "f_email": "Email", "f_msg": "Message", "f_send": "Send",
  "f_privacy": ("I use your data only to reply to you. Details in the ", "privacy notice", "."),
  "foot": "© 2026 Martino Cicerani · VAT number coming soon",
  "foot_links": [("/en/privacy/", "Privacy"), ("/en/cookies/", "Cookies")],
  "thanks_h": "Message sent", "thanks_p": "Thanks, I'll get back to you as soon as I can.", "back": "Back to the site",
  "cv_title": "CV — Martino Cicerani", "cv_desc": "CV of Martino Cicerani, Digital Consultant & Marketing Specialist. Download the PDF in English or Italian.",
  "cv_role": "Digital Consultant & Marketing Specialist",
  "cv_dl": [("/cv/Martino-Cicerani-CV-EN.pdf", "Download CV (PDF, English)"), ("/cv/Martino-Cicerani-CV-IT.pdf", "Scarica CV (PDF, italiano)")],
  "cv_profile_h": "Profile",
  "cv_portfolio": "See the projects in the portfolio",
 },
}

# ---------------------------------------------------------------------------
# Elementi dinamici e casi in evidenza
# ---------------------------------------------------------------------------
TAGS = ["LLM", "Prompt", "Agent", "RAG", "PWA", "SEO", "GEO", "Supabase", "Three.js", "JSON-LD", "Netlify", "Claude API", "Media planning", "Analytics"]

# Righe del terminale animato nell'hero, per vista ("> " = comando, "✓ " = risultato)
TERMINAL = {
 "it": {
  "c": ["> brief: sito bilingue per una casa vacanze", "✓ galleria, recensioni, mappa, WhatsApp", "✓ SEO con dati strutturati", "> deploy", "✓ online · holidayhouse-terrazzagalba.com"],
  "r": ["> whoami", "Digital Consultant · UM Italia", "> esperienza: Mediacom, Wavemaker", "> side projects", "✓ 21 progetti guidando modelli IA"],
  "t": ["> crea una web app per 60 giocatori", "✓ classifiche, voti, fantacalcio", "> aggiungi un gioco 3D", "✓ Curva del Faro · Three.js", "> deploy", "✓ online"],
 },
 "en": {
  "c": ["> brief: bilingual site for a holiday home", "✓ gallery, reviews, map, WhatsApp", "✓ SEO with structured data", "> deploy", "✓ live · holidayhouse-terrazzagalba.com"],
  "r": ["> whoami", "Digital Consultant · UM Italia", "> experience: Mediacom, Wavemaker", "> side projects", "✓ 21 projects guiding AI models"],
  "t": ["> build a web app for 60 players", "✓ standings, ratings, fantasy league", "> add a 3D game", "✓ Curva del Faro · Three.js", "> deploy", "✓ live"],
 },
}

# Slider dei progetti: titolo (deve esistere in PROJECTS, titolo italiano) e frase di apertura IT/EN, nell'ordine di scorrimento
FEATURED = [
 ("Il Capodanno di Nainggolan", "60 amici, una lega vera.", "60 friends, a real league."),
 ("Terrazza Galba", "Una casa vacanze che si trova su Google.", "A holiday home people can find on Google."),
 ("Guida ospiti Terrazza Galba", "La guida della casa, in tasca agli ospiti.", "The house guide, in the guests' pocket."),
 ("TRAQ+AV", "SEO per i motori di risposta AI.", "SEO for AI answer engines."),
 ("Job Application Assistant", "Candidature su misura, in serie.", "Tailored applications, at scale."),
 ("Curva del Faro", "Un gioco di guida 3D, nel browser.", "A 3D driving game, in the browser."),
 ("Money Track", "Le spese personali, sotto controllo.", "Personal spending, under control."),
 ("To do list app", "Attività, viaggi e collezioni in un'app sola.", "Tasks, trips and collections in one app."),
 ("Doc manager", "Ogni bolletta, ritrovata in due tocchi.", "Every bill, found in two taps."),
 ("Tamagotchi", "Un dinosauro da accudire.", "A dinosaur to look after."),
 ("Image Resizer", "Un creativo, tutti i formati social.", "One creative, every social format."),
 ("QR Code Generator", "QR code con il tuo logo al centro.", "QR codes with your logo in the middle."),
 ("Klondike Rush", "Un gioco da tavolo bilanciato con i numeri.", "A board game balanced with numbers."),
 ("Exfil Point", "Un gioco di carte testato prima di stamparlo.", "A card game playtested before printing."),
 ("Robot Car Pad", "Un robot Arduino guidato dal telefono.", "An Arduino robot driven from the phone."),
 ("Patarock: campagna Marketing", "Una campagna social per la Gen Z.", "A social campaign for Gen Z."),
 ("Slamp: proposta Marketing & communication", "Un piano di comunicazione per il design di lusso.", "A communication plan for luxury design."),
]

LABELS = {
 "it": {"feat_eyebrow": "Casi in evidenza", "feat_h": "Problemi veri, strumenti che funzionano.", "problem": "Problema", "solution": "Soluzione", "result": "Risultato",
        "all_h": "Tutti i progetti", "creds": "Esperienza in", "steps_eyebrow": "Come lavoro", "steps_h": "Dal brief al link online, in tre passi.",
        "faq_eyebrow": "Domande frequenti", "faq_h": "Prima di scrivermi"},
 "en": {"feat_eyebrow": "Featured cases", "feat_h": "Real problems, tools that work.", "problem": "Problem", "solution": "Solution", "result": "Result",
        "all_h": "All projects", "creds": "Experience at", "steps_eyebrow": "How I work", "steps_h": "From brief to live link, in three steps.",
        "faq_eyebrow": "FAQ", "faq_h": "Before you write"},
}

CREDS = ["UM Italia", "Mediacom", "Wavemaker", "consulenza per brand come: Sony PlayStation, Honda, Levi’s, J&J Acuvue"]
CREDS_EN = ["UM Italia", "Mediacom", "Wavemaker", "consulting for brands such as: Sony PlayStation, Honda, Levi’s, J&J Acuvue"]

STEPS = {
 "it": [("Brief", "Mi racconti cosa ti serve: obiettivo, contenuti, esempi che ti piacciono. Una chiamata o una mail bastano."),
        ("Prototipo funzionante", "Ricevi un link da provare, non un PDF: vedi il sito vero e chiedi modifiche."),
        ("Online", "Dominio, HTTPS, SEO di base e modulo contatti configurati. Ti spiego come aggiornare i contenuti.")],
 "en": [("Brief", "You tell me what you need: goal, content, examples you like. A call or an email is enough."),
        ("Working prototype", "You get a link to try, not a PDF: you see the real site and ask for changes."),
        ("Live", "Domain, HTTPS, basic SEO and contact form set up. I show you how to update the content.")],
}

FAQ = {
 "it": [("Quanto costa un sito?", "Dipende da sezioni, lingue e funzioni. Ti preparo un preventivo dopo il brief: nessun costo nascosto, l'hosting di un sito vetrina è di solito gratuito o quasi."),
        ("Posso aggiornare i contenuti da solo?", "Sì: testi e progetti stanno in file separati dal codice, e ti mostro come modificarli."),
        ("Quando puoi iniziare?", "I servizi a pagamento partono con l'apertura della mia Partita IVA. Nel frattempo possiamo già parlare del progetto."),
        ("Usi l'AI per sviluppare?", "Sì, e lo dico apertamente: definisco requisiti e regole, guido i modelli, testo e correggo ogni versione.")],
 "en": [("How much does a website cost?", "It depends on sections, languages and features. I send a quote after the brief: no hidden costs, and hosting a showcase site is usually free or nearly so."),
        ("Can I update the content myself?", "Yes: text and projects live in files separate from the code, and I show you how to edit them."),
        ("When can you start?", "Paid services start once my Italian VAT registration is open. Meanwhile we can already discuss your project."),
        ("Do you use AI to build?", "Yes, and I say so openly: I set requirements and rules, guide the models, then test and fix every version.")],
}


# media di anteprima (cartella /media/<slug>/: preview.mp4, poster.webp, thumb.webp)
MEDIA = {"Il Capodanno di Nainggolan": "capodanno", "Terrazza Galba": "terrazza", "Guida ospiti Terrazza Galba": "guida",
         "Money Track": "money", "Job Application Assistant": "jobapp", "Curva del Faro": "curva", "Klondike Rush": "klondike",
         "Tamagotchi": "rexy", "TRAQ+AV": "traq", "QR Code Generator": "qr", "Image Resizer": "resizer", "Exfil Point": "exfil",
         "To do list app": "lista", "Robot Car Pad": "robot", "Patarock: campagna Marketing": "patarock",
         "Slamp: proposta Marketing & communication": "slamp", "Doc manager": "docs"}
VERTICAL = {"rexy"}  # video in verticale (telefono)

LABELS["it"].update({"layout": "Layout", "layouts": [("page", "One page"), ("map", "Mappa")], "for": "Per chi",
    "projects": "Progetti", "mega_hint": "Passa sopra un progetto per l'anteprima, clicca per aprirlo.", "open": "Apri",
    "map_h": "Mappa dei progetti", "map_p": "Ogni nodo è un progetto: passaci sopra per l'anteprima, cliccalo per aprirlo.",
    "map_p_touch": "Tocca un progetto per l'anteprima, toccalo di nuovo per aprirlo.",
    "map_me": "Chi sono", "no_link": "Demo non pubblica", "close": "Chiudi", "settings": "Vista"})
LABELS["en"].update({"layout": "Layout", "layouts": [("page", "One page"), ("map", "Map")], "for": "For",
    "projects": "Projects", "mega_hint": "Hover a project for a preview, click to open it.", "open": "Open",
    "map_h": "Project map", "map_p": "Every node is a project: hover for a preview, click to open it.",
    "map_p_touch": "Tap a project for a preview, tap again to open it.",
    "map_me": "About me", "no_link": "No public demo", "close": "Close", "settings": "View"})
