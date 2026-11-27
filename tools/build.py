#!/usr/bin/env python3
"""Genera index.html (IT) e en/index.html (EN) da un unico set di dati.
Uso: python3 tools/build.py  (dalla radice del repo)"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.martinocicerani.com"

CRANE = ('<svg class="crane" width="34" height="34" viewBox="0 0 34 34" fill="none" stroke="currentColor" '
         'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
         '<path d="M9 31V5"/><path d="M5 31h10"/><path d="M9 5l20 4H9"/><path d="M9 5l-4 4h4"/>'
         '<path d="M9 11l4-2M9 17l4-2M9 23l4-2"/><path d="M25 9v8"/><rect x="22" y="17" width="6" height="5" rx="1"/></svg>')

CATS = {
    "it": {"all": "Tutti", "web": "Web app", "siti": "Siti", "tool": "Tool & AI", "giochi": "Giochi", "mkt": "Marketing"},
    "en": {"all": "All", "web": "Web apps", "siti": "Websites", "tool": "Tools & AI", "giochi": "Games", "mkt": "Marketing"},
}

# c, url, stack, {it: (titolo, descrizione, stato, cta), en: (...)}
PROJECTS = [
    ("web", "https://ilcapodannodinainggolan.com/?guest&lang={lang}", "Supabase · GitHub Pages · PWA", {
        "it": ("Il Capodanno di Nainggolan", "Web app full-stack per una lega di calcio amatoriale (circa 60 giocatori): classifiche, voti reciproci, statistiche e fantacalcio interno. Ruoli presidente, giocatore e ospite.", "In uso", "Entra come ospite"),
        "en": ("Il Capodanno di Nainggolan", "Full-stack web app for an amateur football league (about 60 players): standings, peer ratings, stats and an in-house fantasy league. President, player and guest roles.", "Live", "Enter as guest")}),
    ("siti", "https://holidayhouse-terrazzagalba.com/", "HTML/CSS/JS · Netlify · JSON-LD", {
        "it": ("Terrazza Galba", "Sito bilingue della casa vacanze che gestisco a Terracina: galleria, recensioni, mappa, SEO con dati strutturati e Search Console.", "Online", "Vedi il sito"),
        "en": ("Terrazza Galba", "Bilingual website for the holiday home I manage in Terracina: gallery, reviews, map, SEO with structured data and Search Console.", "Live", "Visit the site")}),
    ("siti", "https://holidayhouse-terrazzagalba.com/guida-ospiti", "HTML/JS · Netlify", {
        "it": ("Guida ospiti Terrazza Galba", "Sito/app per gli ospiti: wifi, raccolta differenziata, check-out, guida della casa e della città.", "Online", "Apri la guida"),
        "en": ("Terrazza Galba guest guide", "Site/app for guests: wifi, recycling, check-out, house and city guide.", "Live", "Open the guide")}),
    ("tool", "https://cartesio89.github.io/traq-av/", "Audit framework", {
        "it": ("TRAQ+AV", "Tool di audit SEO con dettaglio GEO, l'ottimizzazione per i motori di risposta AI.", "In sviluppo", "Apri"),
        "en": ("TRAQ+AV", "SEO audit tool with a GEO focus: optimisation for AI answer engines.", "In development", "Open")}),
    ("tool", "https://job-application-assistant-v2.netlify.app/", "Netlify Functions · Claude API · Chrome", {
        "it": ("Job Application Assistant", "Estrazione degli annunci, tracciamento candidature, CV su misura da 19+ template ed estensione Chrome per LinkedIn. Circa 2.700 righe.", "Online", "Apri"),
        "en": ("Job Application Assistant", "Job post extraction, application tracking, tailored CVs from 19+ templates and a Chrome extension for LinkedIn. About 2,700 lines.", "Live", "Open")}),
    ("web", "https://cartesio89.github.io/Moneymanager-demo/", "IndexedDB · Supabase RLS", {
        "it": ("Money Track", "Gestione delle spese personali arrivata alla versione 6.3: archivio locale e sincronizzazione cloud con sicurezza a livello di riga.", "Demo ospite", "Prova la demo"),
        "en": ("Money Track", "Personal finance tracker now at version 6.3: local storage and cloud sync with row-level security.", "Public demo", "Try the demo")}),
    ("web", "https://cartesio89.github.io/documenti-casa-demo/", "PWA · Service Worker", {
        "it": ("Documenti di casa", "Archivio di fatture, contratti e bollette che funziona offline e si sincronizza quando torna la rete.", "Demo ospite", "Prova la demo"),
        "en": ("Home documents", "Archive for bills, contracts and invoices that works offline and syncs when the connection returns.", "Demo", "Try the demo")}),
    ("tool", "https://image-resizer-mrmarteeno.netlify.app/", "React · Tailwind · Canvas", {
        "it": ("Image Resizer", "Adatta i creativi ai formati delle piattaforme sotto i 500 KB, tutto nel browser.", "Online", "Apri"),
        "en": ("Image Resizer", "Fits creatives to platform formats under 500 KB, entirely in the browser.", "Live", "Open")}),
    ("tool", "https://cartesio89.github.io/qr-generator/", "HTML/JS", {
        "it": ("QR Code Generator", "Generatore di codici QR nel browser.", "Online", "Apri"),
        "en": ("QR Code Generator", "In-browser QR code generator.", "Live", "Open")}),
    ("giochi", "https://cartesio89.github.io/Klondike-rush-Boradgame-demo/", "HTML · Monte Carlo", {
        "it": ("Klondike Rush", "Gioco da tavolo bilanciato con una simulazione Monte Carlo invece che a intuito. Demo digitale.", "Demo", "Apri la demo"),
        "en": ("Klondike Rush", "Board game balanced with a Monte Carlo simulation rather than by gut feeling. Digital demo.", "Demo", "Open the demo")}),
    ("giochi", "https://claude.ai/artifact/QTwJ6WgowaGo53vMKhziYW", "Claude artifact", {
        "it": ("Gioco Tamagotchi", "Pet game con un dinosauro da accudire, rifinito in più versioni. Richiede login Claude.", "Prototipo", "Gioca"),
        "en": ("Tamagotchi game", "Pet game with a dinosaur to look after, refined over several versions. Requires a Claude login.", "Prototype", "Play")}),
    ("mkt", "https://cartesio89.github.io/piani-comunicazione/patarock/", "Piano di comunicazione", {
        "it": ("Campagna digital Wacko’s", "Campagna social per uno snack rivolta alla Gen Z: obiettivi, KPI, concept, timeline organica e paid, budget.", "Online", "Apri"),
        "en": ("Wacko’s digital campaign", "Gen Z social campaign for a snack brand: objectives, KPIs, concepts, organic and paid timeline, budget.", "Live", "Open")}),
    ("mkt", "https://cartesio89.github.io/piani-comunicazione/slamp/", "Piano di comunicazione", {
        "it": ("Slamp — luxury design", "Piano di marketing e comunicazione: competitor, SWOT, personas, calendario editoriale, KPI, budget.", "Online", "Apri"),
        "en": ("Slamp — luxury design", "Marketing and communication plan: competitors, SWOT, personas, editorial calendar, KPIs, budget.", "Live", "Open")}),
]

T = {
 "it": {
  "lang": "it", "path": "/", "other": "/en/", "other_label": "EN",
  "title": "Martino Cicerani — Web app, siti e automazioni AI",
  "desc": "Portfolio di Martino Cicerani: web app, siti e automazioni AI sviluppati guidando modelli IA end-to-end. Progetti, servizi e contatti.",
  "badge": "Sito in allestimento",
  "nav": [("#progetti", "Progetti"), ("#servizi", "Servizi"), ("#profilo", "Chi sono"), ("#articoli", "Articoli"), ("#oltre", "Oltre il codice")],
  "cta": "Richiedi un preventivo",
  "eyebrow": "Sistemi AI · Web app · Siti su misura",
  "h1": "Costruisco software che lavora mentre tu fai altro.",
  "lead": "Sono Martino Cicerani, lavoro nel digital marketing. Parto da un problema reale e costruisco lo strumento che serve, guidando lo sviluppo con l'AI: dall'app per una lega di 60 giocatori alle demo di giochi da tavolo.",
  "path_hr": ("Recruiter / HR", "Vedi profilo e CV"), "path_biz": ("Aziende / professionisti", "Mi serve un sito"),
  "stat1": ("13", "progetti consultabili online"), "stat2": ("60", "utenti reali sull'app calcetto"),
  "stack": "Stack che uso",
  "port_eyebrow": "Portfolio", "port_h": "Progetti",
  "port_intro": "Selezione di progetti sviluppati in autonomia guidando modelli IA end-to-end.",
  "notes": ("https://cartesio89.github.io/note-cv/it.html", "Note e commenti"),
  "github": "Tutto il codice su GitHub",
  "srv_eyebrow": "Servizi", "srv_h": "Il tuo sito, fatto da chi li costruisce davvero.",
  "srv_p": "Siti veloci, bilingue, ottimizzati per Google, con costi di hosting minimi. Tu mi dai i contenuti, io consegno un link funzionante.",
  "srv_note": "I servizi a pagamento partiranno con l'apertura della Partita IVA. Puoi già scrivermi per un primo confronto.",
  "packs": [
   ("Sito vetrina", ["Fino a 5 sezioni", "Bilingue IT/EN", "SEO base e Google Maps", "Form contatti e WhatsApp"], False),
   ("Web app su misura", ["Login e area riservata", "Database con sicurezza per riga", "Classifiche, prenotazioni, gestionali", "Pannello admin"], True),
   ("Automazione AI", ["Agenti per contenuti social", "Email e documenti automatici", "Approvazione umana sempre", "Costi API sotto controllo"], False)],
  "price": "Su preventivo", "popular": "Più richiesto",
  "case_label": "Case study · la casa vacanze che gestisco", "case_h": "Terrazza Galba — Terracina",
  "case_p": "Sito bilingue con galleria, recensioni, mappa, contatto WhatsApp e Airbnb, più una guida digitale per gli ospiti. SEO on-page con dati strutturati, sitemap e Search Console; contenuti separati dal codice; 29 immagini ottimizzate.",
  "case_links": ("Vedi il sito", "Ne voglio uno così"),
  "prof_eyebrow": "Per recruiter", "prof_h": "Il profilo in 30 secondi",
  "prof_p": "Lavoro nel digital marketing (SEO, dati strutturati, formati creativi) e costruisco strumenti guidando l'AI: definisco requisiti e regole, testo, correggo e itero. Non scrivo il codice a mano, e lo dico apertamente.",
  "prof_btn": ("Note sui progetti", "GitHub"),
  "skills_h": "Competenze",
  "skills": ["Prompt engineering", "Agenti AI", "Automazioni", "PWA e offline-first", "Privacy by design (RLS)", "SEO e dati strutturati", "GEO / AI search", "Piani di comunicazione", "Social media"],
  "method_h": "Come lavoro",
  "method": ["Parto da un problema reale, non dalla tecnologia.", "Tengo separati dati reali e demo pubbliche.", "Porto i progetti oltre il prototipo, versione dopo versione.", "Bilancio con i numeri quando posso (es. Monte Carlo)."],
  "art_eyebrow": "Articoli", "art_h": "News tech e AI",
  "art_p": "In arrivo: una selezione di notizie su AI e strumenti digitali, pubblicata qui e su LinkedIn ogni 2-3 giorni.",
  "art_empty": "Primi articoli in preparazione.",
  "oltre_eyebrow": "A 360 gradi", "oltre_h": "Oltre il codice",
  "oltre": [("Calcetto", "Co-presidente di un gruppo di circa 60 giocatori. L'app che usiamo l'ho costruita io."),
            ("Giochi da tavolo", "Ne progetto di miei e li bilancio con le simulazioni. Gioco a Magic: Commander."),
            ("Maker", "Programmo un robot Arduino guidato dal telefono via Bluetooth."),
            ("Casa vacanze", "Gestisco Terrazza Galba a Terracina: sito, guida ospiti e recensioni.")],
  "ct_h": "Parliamone.", "ct_p": "Rispondo entro 48 ore.",
  "ct_reason": "Ti contatto per", "reasons": [("lavoro", "Opportunità di lavoro"), ("sito", "Un sito o una web app"), ("ai", "Un'automazione AI")],
  "f_name": "Nome", "f_email": "Email", "f_msg": "Messaggio", "f_send": "Invia",
  "f_privacy": "Usando questo modulo accetti che i dati vengano usati solo per risponderti.",
  "foot": "© 2026 Martino Cicerani · Partita IVA in arrivo",
  "thanks_h": "Messaggio inviato", "thanks_p": "Grazie, ti rispondo entro 48 ore.", "back": "Torna al sito",
 },
 "en": {
  "lang": "en", "path": "/en/", "other": "/", "other_label": "IT",
  "title": "Martino Cicerani — Web apps, websites and AI automation",
  "desc": "Martino Cicerani's portfolio: web apps, websites and AI automation built by guiding AI models end-to-end. Projects, services and contact.",
  "badge": "Under construction",
  "nav": [("#progetti", "Projects"), ("#servizi", "Services"), ("#profilo", "About"), ("#articoli", "Articles"), ("#oltre", "Beyond code")],
  "cta": "Request a quote",
  "eyebrow": "AI systems · Web apps · Custom websites",
  "h1": "I build software that works while you do something else.",
  "lead": "I'm Martino Cicerani and I work in digital marketing. I start from a real problem and build the tool it needs, guiding development with AI: from an app for a 60-player league to board game demos.",
  "path_hr": ("Recruiters / HR", "See profile and CV"), "path_biz": ("Businesses / professionals", "I need a website"),
  "stat1": ("13", "projects you can open online"), "stat2": ("60", "real users on the football app"),
  "stack": "Stack I use",
  "port_eyebrow": "Portfolio", "port_h": "Projects",
  "port_intro": "Selection of projects developed independently by guiding AI models end-to-end.",
  "notes": ("https://cartesio89.github.io/note-cv/en.html", "Additional notes"),
  "github": "All the code on GitHub",
  "srv_eyebrow": "Services", "srv_h": "Your website, built by someone who actually builds them.",
  "srv_p": "Fast, bilingual, Google-ready websites with minimal hosting costs. You give me the content, I deliver a working link.",
  "srv_note": "Paid services will start once my VAT registration is open. You can already write to me for a first chat.",
  "packs": [
   ("Showcase website", ["Up to 5 sections", "Bilingual IT/EN", "Basic SEO and Google Maps", "Contact form and WhatsApp"], False),
   ("Custom web app", ["Login and private area", "Database with row-level security", "Rankings, bookings, management tools", "Admin panel"], True),
   ("AI automation", ["Agents for social content", "Automated emails and documents", "Always a human approval step", "API costs under control"], False)],
  "price": "On quote", "popular": "Most requested",
  "case_label": "Case study · the holiday home I manage", "case_h": "Terrazza Galba — Terracina",
  "case_p": "Bilingual website with gallery, reviews, map, WhatsApp and Airbnb contact, plus a digital guest guide. On-page SEO with structured data, sitemap and Search Console; content separated from code; 29 optimised images.",
  "case_links": ("Visit the site", "I want one like this"),
  "prof_eyebrow": "For recruiters", "prof_h": "My profile in 30 seconds",
  "prof_p": "I work in digital marketing (SEO, structured data, creative formats) and build tools by guiding AI: I set requirements and rules, test, fix and iterate. I don't write the code by hand, and I say so openly.",
  "prof_btn": ("Project notes", "GitHub"),
  "skills_h": "Skills",
  "skills": ["Prompt engineering", "AI agents", "Automation", "PWA and offline-first", "Privacy by design (RLS)", "SEO and structured data", "GEO / AI search", "Communication plans", "Social media"],
  "method_h": "How I work",
  "method": ["I start from a real problem, not from the technology.", "I keep real data and public demos separate.", "I take projects past the prototype, version after version.", "I balance with numbers when I can (e.g. Monte Carlo)."],
  "art_eyebrow": "Articles", "art_h": "Tech and AI news",
  "art_p": "Coming soon: a selection of news on AI and digital tools, published here and on LinkedIn every 2-3 days.",
  "art_empty": "First articles in the works.",
  "oltre_eyebrow": "The full picture", "oltre_h": "Beyond code",
  "oltre": [("Football", "Co-president of a group of about 60 players. I built the app we use."),
            ("Board games", "I design my own and balance them with simulations. I play Magic: Commander."),
            ("Maker", "I program an Arduino robot driven from my phone over Bluetooth."),
            ("Holiday home", "I manage Terrazza Galba in Terracina: website, guest guide and reviews.")],
  "ct_h": "Let's talk.", "ct_p": "I reply within 48 hours.",
  "ct_reason": "I'm getting in touch about", "reasons": [("lavoro", "A job opportunity"), ("sito", "A website or web app"), ("ai", "An AI automation")],
  "f_name": "Name", "f_email": "Email", "f_msg": "Message", "f_send": "Send",
  "f_privacy": "By using this form you agree that your data is used only to reply to you.",
  "foot": "© 2026 Martino Cicerani · VAT number coming soon",
  "thanks_h": "Message sent", "thanks_p": "Thanks, I'll reply within 48 hours.", "back": "Back to the site",
 },
}

e = html.escape


def head(t, page_path, title, desc, prefix):
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{page_path}">
<link rel="alternate" hreflang="it" href="{SITE}/">
<link rel="alternate" hreflang="en" href="{SITE}/en/">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{page_path}">
<meta property="og:locale" content="{'it_IT' if t['lang']=='it' else 'en_GB'}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/style.css">
</head>"""


def header(t, prefix):
    nav = "".join(f'<a href="{h}">{e(l)}</a>' for h, l in t["nav"])
    return f"""<header class="site-header">
<nav class="wrap nav" aria-label="Principale">
<div class="brand-wrap">
<a class="brand" href="{t['path']}">{CRANE}<span>martinocicerani</span></a>
<span class="badge">{e(t['badge'])}</span>
</div>
<div class="nav-links">{nav}</div>
<div class="lang" role="group" aria-label="Lingua / Language">
<a href="/" {'aria-current="true"' if t['lang']=='it' else ''} hreflang="it" lang="it">IT</a>
<a href="/en/" {'aria-current="true"' if t['lang']=='en' else ''} hreflang="en" lang="en">EN</a>
</div>
<a class="btn btn-dark" href="#contatti">{e(t['cta'])}</a>
</nav>
</header>"""


def page(lang):
    t = T[lang]
    prefix = "" if lang == "it" else "../"
    cats = CATS[lang]
    chips = "".join(
        f'<button type="button" class="chip" data-filter="{k}" aria-pressed="{"true" if k=="all" else "false"}">{e(v)}</button>'
        for k, v in cats.items())
    cards = []
    for c, url, stack, tx in PROJECTS:
        title, desc, status, cta = tx[lang]
        u = url.replace("{lang}", lang)
        cards.append(f"""<article class="card" data-cat="{c}">
<div class="thumb t-{c}"><span>{e(cats[c])}</span><span class="pill">{e(status)}</span></div>
<div class="card-body">
<h3>{e(title)}</h3>
<p>{e(desc)}</p>
<p class="stack">{e(stack)}</p>
<a class="card-link" href="{e(u)}" target="_blank" rel="noopener">{e(cta)} <span aria-hidden="true">→</span></a>
</div>
</article>""")
    packs = []
    for name, items, pop in t["packs"]:
        li = "".join(f"<li>{e(i)}</li>" for i in items)
        packs.append(f"""<div class="pack{' pack-pop' if pop else ''}">
{f'<span class="pill pill-accent">{e(t["popular"])}</span>' if pop else ''}
<h3>{e(name)}</h3>
<p class="price">{e(t['price'])}</p>
<ul>{li}</ul>
</div>""")
    skills = "".join(f"<li>{e(s)}</li>" for s in t["skills"])
    method = "".join(f"<li>{e(s)}</li>" for s in t["method"])
    oltre = "".join(f'<div class="tile"><h3>{e(h)}</h3><p>{e(p)}</p></div>' for h, p in t["oltre"])
    reasons = "".join(
        f'<label class="radio"><input type="radio" name="motivo" value="{v}"{" checked" if i==0 else ""}><span>{e(l)}</span></label>'
        for i, (v, l) in enumerate(t["reasons"]))
    stack = "".join(f"<li>{s}</li>" for s in ["Claude API", "Python", "JavaScript", "Supabase", "GitHub Pages", "Netlify", "PWA", "Chrome Extensions", "React"])
    person = {"@context": "https://schema.org", "@type": "Person", "name": "Martino Cicerani", "url": SITE + t["path"],
              "sameAs": ["https://github.com/Cartesio89"], "knowsAbout": ["SEO", "Generative Engine Optimization", "Web development", "AI automation", "Digital marketing"]}
    thanks = "/grazie/" if lang == "it" else "/en/thanks/"
    return f"""{head(t, t['path'], t['title'], t['desc'], prefix)}
<body>
<a class="skip" href="#main">{'Vai al contenuto' if lang=='it' else 'Skip to content'}</a>
{header(t, prefix)}
<main id="main">
<section class="wrap hero" id="top">
<div class="hero-text">
<p class="eyebrow muted">{e(t['eyebrow'])}</p>
<h1>{e(t['h1'])}</h1>
<p class="lead">{e(t['lead'])}</p>
<div class="paths">
<a class="path" href="#profilo"><span class="path-k">{e(t['path_hr'][0])}</span><span class="path-v">{e(t['path_hr'][1])} →</span></a>
<a class="path path-accent" href="#servizi"><span class="path-k">{e(t['path_biz'][0])}</span><span class="path-v">{e(t['path_biz'][1])} →</span></a>
</div>
</div>
<div class="hero-side">
<div class="portrait" aria-hidden="true"><span>MC</span></div>
<div class="stats">
<div class="stat"><strong>{t['stat1'][0]}</strong><span>{e(t['stat1'][1])}</span></div>
<div class="stat"><strong>{t['stat2'][0]}</strong><span>{e(t['stat2'][1])}</span></div>
</div>
</div>
</section>

<section class="strip" aria-label="{e(t['stack'])}">
<div class="wrap strip-in"><strong>{e(t['stack'])}</strong><ul>{stack}</ul></div>
</section>

<section class="wrap section" id="progetti">
<div class="sec-head">
<div>
<p class="eyebrow">{e(t['port_eyebrow'])}</p>
<h2>{e(t['port_h'])}</h2>
<p class="intro">{e(t['port_intro'])} <a href="{t['notes'][0]}" target="_blank" rel="noopener">{e(t['notes'][1])} →</a></p>
</div>
<div class="chips" role="group" aria-label="Filtro">{chips}</div>
</div>
<div class="grid">
{''.join(cards)}
</div>
<p class="more"><a href="https://github.com/Cartesio89" target="_blank" rel="noopener">{e(t['github'])} →</a></p>
</section>

<section class="dark" id="servizi">
<div class="wrap section">
<div class="srv">
<div class="srv-text">
<p class="eyebrow eyebrow-light">{e(t['srv_eyebrow'])}</p>
<h2>{e(t['srv_h'])}</h2>
<p>{e(t['srv_p'])}</p>
<p class="notice">{e(t['srv_note'])}</p>
</div>
<div class="packs">{''.join(packs)}</div>
</div>
<div class="case">
<a class="case-img" href="https://holidayhouse-terrazzagalba.com/" target="_blank" rel="noopener"><span>holidayhouse-terrazzagalba.com</span></a>
<div class="case-text">
<p class="eyebrow eyebrow-light">{e(t['case_label'])}</p>
<h3>{e(t['case_h'])}</h3>
<p>{e(t['case_p'])}</p>
<p class="case-links"><a href="https://holidayhouse-terrazzagalba.com/" target="_blank" rel="noopener">{e(t['case_links'][0])} →</a> <a href="#contatti" class="light">{e(t['case_links'][1])}</a></p>
</div>
</div>
</div>
</section>

<section class="wrap section profile" id="profilo">
<div class="profile-text">
<p class="eyebrow">{e(t['prof_eyebrow'])}</p>
<h2>{e(t['prof_h'])}</h2>
<p>{e(t['prof_p'])}</p>
<p class="btns"><a class="btn btn-dark" href="{t['notes'][0]}" target="_blank" rel="noopener">{e(t['prof_btn'][0])}</a> <a class="btn btn-line" href="https://github.com/Cartesio89" target="_blank" rel="noopener">{e(t['prof_btn'][1])}</a></p>
</div>
<div class="profile-cards">
<div class="box"><h3>{e(t['skills_h'])}</h3><ul class="tags">{skills}</ul></div>
<div class="box"><h3>{e(t['method_h'])}</h3><ul class="list">{method}</ul></div>
</div>
</section>

<section class="light-band" id="articoli">
<div class="wrap section">
<p class="eyebrow">{e(t['art_eyebrow'])}</p>
<h2>{e(t['art_h'])}</h2>
<p class="intro">{e(t['art_p'])}</p>
<div class="articles" data-lang="{lang}" data-empty="{e(t['art_empty'])}" data-src="/data/articoli.json"></div>
</div>
</section>

<section class="wrap section" id="oltre">
<p class="eyebrow">{e(t['oltre_eyebrow'])}</p>
<h2>{e(t['oltre_h'])}</h2>
<div class="tiles">{oltre}</div>
</section>

<section class="accent-band" id="contatti">
<div class="wrap section contact">
<div class="contact-text"><h2>{e(t['ct_h'])}</h2><p>{e(t['ct_p'])}</p></div>
<form class="form" name="contatti" method="POST" action="{thanks}" data-netlify="true" netlify-honeypot="bot-field">
<input type="hidden" name="form-name" value="contatti">
<input type="hidden" name="lingua" value="{lang}">
<p class="hp"><label>Non compilare <input name="bot-field"></label></p>
<fieldset><legend>{e(t['ct_reason'])}</legend><div class="radios">{reasons}</div></fieldset>
<div class="row">
<label>{e(t['f_name'])}<input type="text" name="nome" required autocomplete="name"></label>
<label>{e(t['f_email'])}<input type="email" name="email" required autocomplete="email"></label>
</div>
<label>{e(t['f_msg'])}<textarea name="messaggio" rows="5" required></textarea></label>
<p class="small">{e(t['f_privacy'])}</p>
<button class="btn btn-dark" type="submit">{e(t['f_send'])}</button>
</form>
</div>
</section>
</main>
<footer class="wrap footer">
<span>{e(t['foot'])}</span>
<span class="foot-links"><a href="https://github.com/Cartesio89" target="_blank" rel="noopener">GitHub</a><a href="{t['notes'][0]}" target="_blank" rel="noopener">{e(t['notes'][1])}</a></span>
</footer>
<script type="application/ld+json">{json.dumps(person, ensure_ascii=False)}</script>
<script src="/js/main.js" defer></script>
</body>
</html>
"""


def thanks_page(lang):
    t = T[lang]
    path = "/grazie/" if lang == "it" else "/en/thanks/"
    prefix = "../" if lang == "it" else "../../"
    h = head(t, path, t['thanks_h'] + ' — Martino Cicerani', t['thanks_p'], prefix).replace('<head>', '<head>\n<meta name="robots" content="noindex">', 1)
    return f"""{h}
<body>
{header(t, prefix)}
<main class="wrap section thanks"><h1>{e(t['thanks_h'])}</h1><p class="lead">{e(t['thanks_p'])}</p><p><a class="btn btn-dark" href="{t['path']}">{e(t['back'])}</a></p></main>
</body>
</html>
"""


def write(rel, s):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(s)


if __name__ == "__main__":
    write("index.html", page("it"))
    write("en/index.html", page("en"))
    write("grazie/index.html", thanks_page("it"))
    write("en/thanks/index.html", thanks_page("en"))
    print("ok")
