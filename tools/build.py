#!/usr/bin/env python3
"""Genera tutte le pagine HTML (IT/EN) e la sitemap.
Testi e progetti: tools/content.py · Testi legali: tools/legal.py
Uso: python3 tools/build.py  (dalla radice del repo; Netlify lo esegue a ogni deploy)"""
import html, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import (SITE, EMAIL, LINKEDIN, GITHUB, CATS, PROJECTS, EXPERIENCE, EDUCATION, T,  # noqa: E402
                     TAGS, TERMINAL, FEATURED, LABELS, CREDS, CREDS_EN, STEPS, FAQ, CAT_ORDER, ALSO, MEDIA, VERTICAL)
import legal  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape

# pagine equivalenti nelle due lingue (per selettore lingua e hreflang)
PAGES = {
    "home": {"it": "/", "en": "/en/"},
    "cv": {"it": "/cv/", "en": "/en/cv/"},
    "privacy": {"it": "/privacy/", "en": "/en/privacy/"},
    "cookie": {"it": "/cookie/", "en": "/en/cookies/"},
    "thanks": {"it": "/grazie/", "en": "/en/thanks/"},
}
# le news vivono su un sito a parte (GitHub Pages): pubblicarle non consuma crediti Netlify
NEWS_SITE = "https://news.martinocicerani.com"
NEWS_URL = {"it": NEWS_SITE + "/", "en": NEWS_SITE + "/en/"}
FEED = NEWS_SITE + "/feed.json"
NEWS = {"it": {"title": "News tech e AI — Martino Cicerani", "desc": "Le news su AI e strumenti digitali selezionate e commentate da Martino Cicerani, dalla più recente.",
               "h": "News", "p": "Notizie su AI e strumenti digitali, dalla più recente. Le pubblico qui e su LinkedIn.",
               "empty": "Le prime news arrivano a breve.", "read": "Leggi", "btn": "News"},
        "en": {"title": "Tech and AI news — Martino Cicerani", "desc": "News on AI and digital tools selected and commented by Martino Cicerani, newest first.",
               "h": "News", "p": "News on AI and digital tools, newest first. I publish them here and on LinkedIn.",
               "empty": "The first news is coming soon.", "read": "Read", "btn": "News"}}
SHORT = {"it": {"tool": "Tool"}, "en": {"tool": "Tools"}}
# Lingua scelta: si ricorda e, se apri una pagina nell'altra lingua (es. un link a /cv/ dopo aver scelto EN), porta alla pagina equivalente.
# Il selettore IT/EN aggiorna la scelta prima di cambiare pagina. Niente redirect per chi non ha mai scelto (motori di ricerca compresi).
LANG_BOOT = ("<script>(function(){try{var c=document.documentElement.lang,s=localStorage.getItem('mc-lang');"
             "if(s&&s!==c){var l=document.querySelector('link[rel=alternate][hreflang=\"'+s+'\"]');"
             "if(l){location.replace(new URL(l.href).pathname+location.search+location.hash);return;}}"
             "localStorage.setItem('mc-lang',c);"
             "document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-setlang]');"
             "if(a)localStorage.setItem('mc-lang',a.getAttribute('data-setlang'));},true);}catch(x){}})();</script>")
# pioggia di caratteri stile matrix (canvas animato da main.js)
RAIN = '<canvas class="rain" aria-hidden="true"></canvas>'

CRANE = ('<svg class="crane" width="34" height="34" viewBox="0 0 34 34" fill="none" stroke="currentColor" '
         'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
         '<path d="M9 31V5"/><path d="M5 31h10"/><path d="M9 5l20 4H9"/><path d="M9 5l-4 4h4"/>'
         '<path d="M9 11l4-2M9 17l4-2M9 23l4-2"/><path d="M25 9v8"/><rect x="22" y="17" width="6" height="5" rx="1"/></svg>')

# Imposta la vista prima del rendering (niente "flash"): ?view=c|r|t oppure scelta salvata; altrimenti mostra la scelta iniziale.
VIEW_BOOT = ("<script>(function(){var d=document.documentElement,v=null,m={cliente:'c',client:'c',recruiter:'r',hr:'r',tutto:'t',all:'t',c:'c',r:'r',t:'t'};"
             "try{var q=new URLSearchParams(location.search).get('view');if(q&&m[q]){v=m[q];localStorage.setItem('mc-view',v);}"
             "else{v=localStorage.getItem('mc-view');}}catch(x){}"
             "if(v!=='c'&&v!=='r'&&v!=='t'){v='t';d.setAttribute('data-gate','1');}d.setAttribute('data-view',v);var L='page';try{var ql=new URLSearchParams(location.search).get('layout');if(ql==='map'||ql==='page'){L=ql;localStorage.setItem('mc-layout',L);}else{L=localStorage.getItem('mc-layout')||'page';}}catch(x){}d.setAttribute('data-layout',L==='map'?'map':'page');d.classList.add('js');})();</script>")

ICONS = {
    "app": '<rect x="9" y="3" width="14" height="26" rx="3"/><path d="M14 25h4"/>',
    "siti": '<circle cx="16" cy="16" r="11"/><path d="M5 16h22M16 5c4 4 4 18 0 22M16 5c-4 4-4 18 0 22"/>',
    "tool": '<path d="M19 4a6 6 0 0 0-6 8l-8 8 4 4 8-8a6 6 0 0 0 8-6l-4 4-4-1-1-4z"/>',
    "giochi": '<rect x="4" y="10" width="24" height="13" rx="6"/><path d="M10 14v5M7.5 16.5h5"/><circle cx="21" cy="15" r="1"/><circle cx="23" cy="18" r="1"/>',
    "marketing": '<path d="M5 13v6h4l10 5V8L9 13z"/><path d="M23 12a5 5 0 0 1 0 8"/><path d="M10 19l2 7h3l-1.5-7"/>',
}


def head(lang, key, title, desc, noindex=False, boot=False):
    path = PAGES[key][lang]
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{PAGES[key][l]}">' for l in ("it", "en"))
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{'<meta name="robots" content="noindex">' if noindex else ''}
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
{alt}<link rel="alternate" hreflang="x-default" href="{SITE}{PAGES[key]['it']}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:locale" content="{'it_IT' if lang == 'it' else 'en_GB'}">
<link rel="icon" href="/assets/logo.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<meta name="theme-color" content="#15171C">
<link rel="preload" href="/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/space-grotesk.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/jetbrains-mono.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/style.css">
{LANG_BOOT}
{VIEW_BOOT if boot else ''}
</head>"""


CURRENT = ' aria-current="true"'
ALT = {"it": "Martino Cicerani al lago", "en": "Martino Cicerani at a lake"}
ROLE = {"it": "Digital Consultant & Marketing Specialist", "en": "Digital Consultant & Marketing Specialist"}


BRAND = ('<img class="logo" src="/assets/logo.svg" width="38" height="38" alt="">'
         '<span class="mx" aria-label="Martino Cicerani"><span class="mx-t" aria-hidden="true" data-text="martino.cicerani">martino.cicerani</span></span>')


def header(lang, key):
    t = T[lang]
    L = LABELS[lang]
    home = key == "home"
    base = "" if home else t["root"]
    links = "".join(f'<a href="{base}{h}" data-modes="{m}">{e(l)}</a>' for h, l, m in t["nav"] if h != "#casi")
    proj = (f'<button type="button" class="mega-btn" aria-expanded="false" aria-controls="mega">{e(L["projects"])} <span aria-hidden="true">▾</span></button>'
            if home else f'<a href="{base}#casi">{e(L["projects"])}</a>')
    langs = "".join(
        f'<a href="{PAGES[key][l]}" hreflang="{l}" lang="{l}" data-setlang="{l}"{CURRENT if l == lang else ""}>{l.upper()}</a>'
        for l in ("it", "en"))
    sub = ""
    if home:
        vb = "".join(f'<button type="button" class="seg-btn" data-set-view="{v}" aria-pressed="false">{e(l)}</button>' for v, l in t["views"])
        lb = "".join(f'<button type="button" class="seg-btn" data-set-layout="{v}" aria-pressed="false">{e(l)}</button>' for v, l in L["layouts"])
        sub = f"""<div class="subbar" id="subbar">
<div class="wrap subbar-in">
<div class="seg" role="group" aria-label="{e(L['for'])}"><span class="seg-label">{e(L['for'])}</span>{vb}</div>
<div class="seg" role="group" aria-label="{e(L['layout'])}"><span class="seg-label">{e(L['layout'])}</span>{lb}</div>
</div>
</div>"""
    toggle = (f'<button type="button" class="sub-toggle" aria-expanded="false" aria-controls="subbar">'
              f'<span aria-hidden="true">⚙</span> {e(L["settings"])}</button>') if home else ""
    mega = mega_menu(lang) if home else ""
    return f"""<header class="site-header">
<div class="wrap bar">
<a class="brand" href="{t['root']}">{BRAND}</a>
<span class="badge">{CRANE}<span>{e(t['badge'])}</span></span>
<nav class="nav-links" aria-label="{'Sezioni' if lang == 'it' else 'Sections'}">{proj}{links}{toggle}</nav>
<div class="lang" role="group" aria-label="Lingua / Language">{langs}</div>
<a class="btn btn-dark nav-cta" href="{base}#contatti">{e(t['cta'])}</a>
</div>
{sub}
{mega}
</header>"""


def proj_data(lang):
    """Dati dei progetti per tendina, mappa e anteprime (JSON nella pagina)."""
    out = []
    for i, (c, url, stack, feat, tx) in enumerate(PROJECTS):
        title, desc, status, cta = tx[lang]
        m = MEDIA.get(tx["it"][0])
        out.append({"i": i, "t": title, "d": desc, "s": stack, "st": status, "u": (url or "").replace("{lang}", lang),
                    "k": cta, "c": c, "cat": CATS[lang][c], "f": feat, "m": m or "", "v": 1 if m in VERTICAL else 0})
    return out


def mega_menu(lang):
    L = LABELS[lang]
    cols = []
    for c in CAT_ORDER:
        items = []
        for i, (cc, url, stack, feat, tx) in enumerate(PROJECTS):
            if cc != c and c not in ALSO.get(tx["it"][0], []):
                continue
            title, desc, status, cta = tx[lang]
            u = (url or "").replace("{lang}", lang)
            attrs = f'href="{e(u)}" target="_blank" rel="noopener"' if u else 'href="#" aria-disabled="true"'
            items.append(f'<li><a class="pv-item" data-p="{i}" {attrs}><span>{e(title)}</span><small>{e(status)}</small></a></li>')
        cols.append(f'<div class="mega-cat"><p class="mega-h"><svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[c]}</svg>{e(CATS[lang][c])}</p><ul>{"".join(items)}</ul></div>')
    return f"""<div class="mega" id="mega" hidden>
<div class="wrap mega-in">
<div class="mega-list">{''.join(cols)}<p class="mega-hint">{e(L['mega_hint'])}</p></div>
{preview_panel(lang, 'mega-pv')}
</div>
</div>"""


def preview_panel(lang, cls):
    L = LABELS[lang]
    x = f'<button type="button" class="pv-x" aria-label="{e(L["close"])}">×</button>' if cls == "map-pv" else ""
    return f"""<div class="pv {cls}" aria-live="polite">{x}
<div class="pv-media"></div>
<div class="pv-text">
<p class="pv-cat"></p>
<h3 class="pv-t"></h3>
<p class="pv-d"></p>
<p class="pv-s"></p>
<a class="btn btn-accent pv-open" target="_blank" rel="noopener" href="#">{e(L['open'])} →</a>
<p class="pv-none small">{e(L['no_link'])}</p>
</div>
</div>"""


def map_section(lang):
    L = LABELS[lang]
    def hub(c):
        inner = f'<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[c]}</svg><span class="hub-l">{e(CATS[lang][c])}</span><span class="hub-s" aria-hidden="true">{e(SHORT[lang].get(c, CATS[lang][c]))}</span>'
        return f'<div class="hub t-{c}" data-hub="{c}">{inner}</div>'
    hubs = "".join(hub(c) for c in CAT_ORDER)
    games = []
    for i, (c, url, stack, feat, tx) in enumerate(PROJECTS):
        if c != "giochi":
            continue
        u = (url or "").replace("{lang}", lang)
        m = MEDIA.get(tx["it"][0])
        img = f'<img src="/media/{m}/thumb.webp" alt="" loading="lazy" width="40" height="40">' if m else f'<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[c]}</svg>'
        games.append(f'<a class="gs-item pv-item" data-p="{i}" data-feat="{feat}" href="{e(u)}" target="_blank" rel="noopener"><span class="node-ico">{img}</span><span class="node-t">{e(tx[lang][0])}</span></a>')
    # su mobile i giochi stanno in un riquadro che scorre di lato (3 visibili, barra sotto)
    games_pop = f'<div class="games-strip" role="group" aria-label="{e(CATS[lang]["giochi"])}"><div class="gs-track">{"".join(games)}</div><div class="gs-bar" aria-hidden="true"><i></i></div></div>'
    nodes = []
    for i, (c, url, stack, feat, tx) in enumerate(PROJECTS):
        title = tx[lang][0]
        u = (url or "").replace("{lang}", lang)
        m = MEDIA.get(tx["it"][0])
        img = f'<img src="/media/{m}/thumb.webp" alt="" loading="lazy" width="40" height="40">' if m else f'<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[c]}</svg>'
        attrs = f'href="{e(u)}" target="_blank" rel="noopener"' if u else 'href="#" aria-disabled="true"'
        nodes.append(f'<a class="node pv-item t-{c}" data-p="{i}" data-cat="{c}" data-also="{' '.join(ALSO.get(tx['it'][0], []))}" data-feat="{feat}" {attrs}><span class="node-ico">{img}</span><span class="node-t">{e(title)}</span></a>')
    nb = NEWS_URL[lang]
    return f"""<section class="mapview" id="mappa" aria-labelledby="map-h">
<div class="wrap map-head">
<a class="news-btn" href="{nb}"><span class="nb-a nb-l" aria-hidden="true">›</span><span class="nb-t">NEWS</span><span class="nb-a nb-r" aria-hidden="true">‹</span></a>
<h2 id="map-h">{e(L['map_h'])}</h2><p class="intro"><span class="map-p-hover">{e(L['map_p'])}</span><span class="map-p-touch">{e(L['map_p_touch'])}</span></p>
</div>
<div class="map-scroll">
<div class="map" data-lang="{lang}">
<svg class="map-lines" aria-hidden="true"></svg>
<a class="me-node mxbg" href="{T[lang]['cv']}">{RAIN}<picture><source srcset="/assets/martino.webp" type="image/webp"><img src="/assets/martino.jpg" alt="" width="84" height="84"></picture><span>Martino Cicerani</span><small>{e(ROLE[lang])}</small></a>
{hubs}
{''.join(nodes)}
{games_pop}
</div>
</div>
{preview_panel(lang, 'map-pv')}
</section>"""


def footer(lang):
    t = T[lang]
    links = "".join(f'<a href="{h}">{e(l)}</a>' for h, l in t["foot_links"])
    return f"""<footer class="footer">
<div class="wrap footer-in">
<span>{e(t['foot'])}</span>
<span class="foot-links">{links}<a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a><a href="{GITHUB}" target="_blank" rel="noopener">GitHub</a></span>
</div>
</footer>"""


def person_ld(lang):
    return json.dumps({
        "@context": "https://schema.org", "@type": "Person", "name": "Martino Cicerani",
        "jobTitle": "Digital Consultant", "url": SITE + T[lang]["root"],
        "worksFor": {"@type": "Organization", "name": "UM Italia"},
        "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Sapienza Università di Roma"}, {"@type": "EducationalOrganization", "name": "24Ore Business School"}],
        "sameAs": [LINKEDIN, GITHUB],
        "knowsAbout": ["Digital marketing", "Media planning", "SEO", "Generative Engine Optimization", "AI automation", "Web development"],
    }, ensure_ascii=False)


def exp_list(lang, n=None):
    items = EXPERIENCE[lang][:n] if n else EXPERIENCE[lang]
    return "".join(
        f'<li><div class="exp-top"><strong>{e(r)}</strong><span>{e(d)}</span></div><div class="exp-co">{e(c)}</div><p>{e(x)}</p></li>'
        for r, c, d, x in items)


def edu_list(lang):
    return "".join(f'<li><strong>{e(a)}</strong><div class="exp-co">{e(b)} · {e(c)}</div></li>' for a, b, c in EDUCATION[lang])


MOCKS = {
    "app": '<div class="mock mock-app" aria-hidden="true"><div class="mbar"><i></i><i></i><i></i></div><div class="mbody"><div class="mrow"><b></b><span></span><em>9.25</em></div><div class="mrow"><b></b><span></span><em>8.50</em></div><div class="mrow"><b></b><span></span><em>8.00</em></div><div class="mrow"><b></b><span></span><em>7.75</em></div></div></div>',
    "site": '<div class="mock mock-site" aria-hidden="true"><div class="mbar"><i></i><i></i><i></i></div><div class="mbody"><div class="mhero"></div><span class="ml w80"></span><span class="ml w60"></span><span class="mbtn"></span></div></div>',
    "tool": '<div class="mock mock-tool" aria-hidden="true"><div class="mbar"><i></i><i></i><i></i></div><div class="mbody"><code>&gt; estrai annuncio</code><code>✓ requisiti: 12</code><code>&gt; genera CV</code><code>✓ match 87%</code></div></div>',
    "chart": '<div class="mock mock-chart" aria-hidden="true"><div class="mbar"><i></i><i></i><i></i></div><div class="mbody"><span style="--h:40%"></span><span style="--h:65%"></span><span style="--h:52%"></span><span style="--h:85%"></span><span style="--h:72%"></span></div></div>',
    "docs": '<div class="mock mock-docs" aria-hidden="true"><div class="mbar"><i></i><i></i><i></i></div><div class="mbody"><div class="mrow"><b>PDF</b><span></span><em>✓</em></div><div class="mrow"><b>PDF</b><span></span><em>✓</em></div><div class="mrow"><b>JPG</b><span></span><em>✓</em></div><div class="mrow"><b>PDF</b><span></span><em>↻</em></div></div></div>',
    "game": '<div class="mock mock-game" aria-hidden="true"><div class="road"><span></span></div><div class="car"></div></div>',
}


def thumb_img(tx):
    m = MEDIA.get(tx["it"][0])
    return f'<img class="thumb-img" src="/media/{m}/thumb.webp" alt="" loading="lazy" width="640" height="360">' if m else ""


def feat_media(title, kind, mocks, lang):
    m = MEDIA.get(title)
    if not m:
        return mocks[kind]
    vert = " vid-vert" if m in VERTICAL else ""
    # il video si scarica solo se lo chiedi: passaggio del mouse (desktop) o tasto ▶ (sempre)
    lbl = "Guarda l'anteprima" if lang == "it" else "Watch the preview"
    return (f'<div class="vid{vert}"><video muted loop playsinline preload="none" data-poster="/media/{m}/poster.webp" '
            f'data-src="/media/{m}/preview.mp4" aria-hidden="true"></video>'
            f'<button type="button" class="vid-play" aria-label="{lbl}" aria-pressed="false"><span aria-hidden="true">▶</span></button></div>')


def home(lang):
    t = T[lang]
    L = LABELS[lang]
    cats = CATS[lang]
    by_title = {p[4]["it"][0]: p for p in PROJECTS}
    mocks = dict(MOCKS)
    if lang == "en":
        mocks["tool"] = mocks["tool"].replace("estrai annuncio", "extract job post").replace("requisiti", "requirements").replace("genera CV", "generate CV")
    gate_btns = "".join(
        f'<button type="button" class="gate-btn" data-set-view="{v}"><span class="gate-t">{e(a)}</span><span class="gate-s">{e(b)}</span></button>'
        for v, a, b in t["gate"])
    heroes = []
    for v, (eb, h1, lead, c1, c2) in t["hero"].items():
        tag = "h1" if v == "t" else "p"
        heroes.append(f"""<div class="hero-v" data-v="{v}">
<p class="eyebrow muted">{e(eb)}</p>
<{tag} class="h1">{e(h1)}</{tag}>
<p class="lead">{e(lead)}</p>
<p class="btns"><a class="btn btn-accent" href="{c1[0]}">{e(c1[1])}</a> <a class="btn btn-line" href="{c2[0]}">{e(c2[1])}</a></p>
</div>""")
    terms = "".join(
        f'<div class="term-body hero-v" data-v="{v}" data-lines="{e(json.dumps(lines, ensure_ascii=False))}">'
        + "".join(f'<div class="tl{" ok" if ln.startswith("✓") else (" cmd" if ln.startswith(">") else "")}">{e(ln)}</div>' for ln in lines)
        + "</div>"
        for v, lines in TERMINAL[lang].items())
    stats = "".join(
        f'<div class="stat"><strong data-count="{a.rstrip("+")}" data-suffix="{"+" if a.endswith("+") else ""}">{a}</strong><span>{e(b)}</span></div>'
        for a, b in t["stats"])
    creds = "".join(f"<li>{e(c)}</li>" for c in (CREDS if lang == "it" else CREDS_EN))
    tags = "".join(f"<li>{e(x)}</li>" for x in TAGS)
    # slider dei progetti
    feats = []
    for k, (title, hook_it, hook_en) in enumerate(FEATURED):
        p = by_title[title]
        cat, url, stack = p[0], (p[1] or "").replace("{lang}", lang), p[2]
        name, desc, status, cta = p[4][lang]
        link = f'<a class="btn btn-dark" href="{e(url)}" target="_blank" rel="noopener">{e(cta)} <span aria-hidden="true">→</span></a>' if url else ""
        feats.append(f"""<article class="feat" aria-roledescription="slide" aria-label="{k + 1} / {len(FEATURED)}">
<div class="feat-visual t-{cat}">{feat_media(title, 'app', mocks, lang)}</div>
<div class="feat-text">
<p class="feat-tag">{e(cats[cat])} · <span>{e(status)}</span></p>
<h3>{e(hook_it if lang == 'it' else hook_en)}</h3>
<p class="feat-name">{e(name)}</p>
<p class="feat-desc">{e(desc)}</p>
<p class="feat-stack">{e(stack)}</p>
{link}
</div>
</article>""")
    chips = "".join(
        f'<button type="button" class="chip" data-filter="{k}" aria-pressed="false">{e(v)}</button>' for k, v in cats.items())
    cards = []
    for c, url, stack, feat, tx in PROJECTS:
        title, desc, status, cta = tx[lang]
        link = ""
        if url:
            u = url.replace("{lang}", lang)
            link = f'<a class="card-link" href="{e(u)}" target="_blank" rel="noopener">{e(cta)} <span aria-hidden="true">→</span></a>'
        cards.append(f"""<article class="card" data-cat="{' '.join([c] + ALSO.get(tx['it'][0], []))}" data-feat="{feat}">
<div class="thumb t-{c}">{thumb_img(tx)}<span class="thumb-l">{e(cats[c])}</span><span class="pill">{e(status)}</span><svg class="thumb-ico" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[c]}</svg></div>
<div class="card-body">
<h3>{e(title)}</h3>
<p class="desc">{e(desc)}</p>
<p class="stack">{e(stack)}</p>
{link}
</div>
</article>""")
    packs = "".join(
        f'<div class="pack reveal"><h3>{e(n)}</h3><p class="price">{e(t["price"])}</p><ul>{"".join(f"<li>{e(i)}</li>" for i in it)}</ul></div>'
        for n, it in t["packs"])
    steps = "".join(f'<li class="step reveal"><span class="step-n">{i}</span><h3>{e(a)}</h3><p>{e(b)}</p></li>'
                    for i, (a, b) in enumerate(STEPS[lang], 1))
    faq = "".join(f'<details class="faq-item"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ[lang])
    skills = "".join(f"<li>{e(s)}</li>" for s in t["skills"])
    reasons = "".join(
        f'<label class="radio"><input type="radio" name="motivo" value="{v}"{" checked" if i == 0 else ""}><span>{e(l)}</span></label>'
        for i, (v, l) in enumerate(t["reasons"]))
    fp = t["f_privacy"]
    return f"""{head(lang, 'home', t['title'], t['desc'], boot=True)}
<body>
<a class="skip" href="#main">{e(t['skip'])}</a>
<div class="gate" role="dialog" aria-modal="true" aria-labelledby="gate-h" hidden>
<div class="gate-box">
<div class="gate-brand"><picture><source srcset="/assets/martino.webp" type="image/webp"><img class="avatar avatar-sm" src="/assets/martino.jpg" width="204" height="204" alt="{e(ALT[lang])}"></picture><span>martinocicerani</span></div>
<h2 id="gate-h">{e(t['gate_h'])}</h2>
<p class="gate-p">{e(t['gate_p'])}</p>
<div class="gate-btns">{gate_btns}</div>
<button type="button" class="gate-skip" data-set-view="t">{e(t['gate_skip'])}</button>
</div>
</div>
{header(lang, 'home')}
{map_section(lang)}
<main id="main">
<section class="hero-wrap sec" id="top" data-modes="crt">
<div class="glow" aria-hidden="true"></div>
<div class="wrap hero">
<div class="hero-text"><a class="me mxbg" href="{t['cv']}">{RAIN}<picture><source srcset="/assets/martino.webp" type="image/webp"><img class="avatar" src="/assets/martino.jpg" width="204" height="204" alt="{e(ALT[lang])}"></picture><div><strong>Martino Cicerani</strong><span>{e(ROLE[lang])}</span></div></a>{''.join(heroes)}</div>
<div class="term news-box reveal"><div class="term-bar"><i aria-hidden="true"></i><i aria-hidden="true"></i><i aria-hidden="true"></i><a class="news-h" href="{NEWS_URL[lang]}">NEWS <span aria-hidden="true">→</span></a></div><div class="news-idle" aria-hidden="true">{terms}</div><ol class="news-list" data-lang="{lang}" data-src="{FEED}" hidden></ol></div>
</div>
<div class="wrap stats">{stats}</div>
<div class="wrap creds"><span>{e(L['creds'])}</span><ul>{creds}</ul></div>
</section>

<section class="marquee sec" id="stack" data-modes="crt" aria-label="{e(t['stack'])}">
<ul class="marquee-track">{tags}{tags}</ul>
</section>

<section class="wrap section sec" id="casi" data-modes="crt">
<p class="eyebrow">{e(L['feat_eyebrow'])}</p>
<h2 class="reveal">{e(L['feat_h'])}</h2>
<div class="slider" data-autoplay="4000">
<div class="sl-view" tabindex="0" aria-roledescription="carousel" aria-label="{e(L['feat_eyebrow'])}"><div class="sl-track">{''.join(feats)}</div></div>
<div class="slider-ctrl">
<button type="button" class="sl-btn sl-prev" aria-label="{'Caso precedente' if lang == 'it' else 'Previous case'}"><span aria-hidden="true">←</span></button>
<div class="sl-dots" role="group" aria-label="{'Scegli un progetto' if lang == 'it' else 'Pick a project'}"></div>
<span class="sl-count" aria-live="polite"></span>
<button type="button" class="sl-btn sl-next" aria-label="{'Caso successivo' if lang == 'it' else 'Next case'}"><span aria-hidden="true">→</span></button>
<button type="button" class="sl-btn sl-play" aria-pressed="true" aria-label="{'Pausa scorrimento automatico' if lang == 'it' else 'Pause autoplay'}" data-l-pause="{'Pausa scorrimento automatico' if lang == 'it' else 'Pause autoplay'}" data-l-play="{'Avvia scorrimento automatico' if lang == 'it' else 'Start autoplay'}"><span aria-hidden="true">❚❚</span></button>
</div>
</div>
</section>

<section class="wrap section sec sec-tight" id="progetti" data-modes="crt">
<div class="sec-head">
<div>
<p class="eyebrow">{e(t['port_eyebrow'])}</p>
<h2>{e(L['all_h'])}</h2>
<p class="intro">{e(t['port_intro'])} <a href="{t['notes'][0]}" target="_blank" rel="noopener">{e(t['notes'][1])} →</a></p>
</div>
<div class="chips" role="group" aria-label="{'Filtra progetti' if lang == 'it' else 'Filter projects'}">{chips}</div>
</div>
<p class="swipe" aria-hidden="true">{e(t['swipe'])} →</p>
<div class="grid" tabindex="0" aria-label="{e(L['all_h'])}">
{''.join(cards)}
</div>
<p class="more"><a href="{GITHUB}" target="_blank" rel="noopener">{e(t['github'])} →</a></p>
</section>

<section class="dark sec" id="servizi" data-modes="ct">
<div class="wrap section">
<div class="srv">
<div class="srv-text">
<p class="eyebrow eyebrow-light">{e(t['srv_eyebrow'])}</p>
<h2>{e(t['srv_h'])}</h2>
<p>{e(t['srv_p'])}</p>
<p class="notice">{e(t['srv_note'])}</p>
</div>
<div class="packs">{packs}</div>
</div>
</div>
</section>

<section class="wrap section sec" id="metodo" data-modes="ct">
<p class="eyebrow">{e(L['steps_eyebrow'])}</p>
<h2 class="reveal">{e(L['steps_h'])}</h2>
<ol class="steps">{steps}</ol>
</section>

<section class="wrap section profile sec" id="profilo" data-modes="rt">
<div class="profile-text">
<picture class="portrait"><source srcset="/assets/martino-ritratto.webp" type="image/webp"><img src="/assets/martino-ritratto.jpg" width="600" height="800" loading="lazy" alt="{e(ALT[lang])}"></picture>
<p class="eyebrow">{e(t['prof_eyebrow'])}</p>
<h2>{e(t['prof_h'])}</h2>
<p>{e(t['prof_p'])}</p>
<p class="btns"><a class="btn btn-dark" href="{t['cv']}">{e(t['prof_btn'][0])}</a> <a class="btn btn-line" href="{LINKEDIN}" target="_blank" rel="noopener">{e(t['prof_btn'][1])}</a></p>
</div>
<div class="profile-cards">
<div class="box box-wide reveal"><h3>{e(t['exp_h'])}</h3><ul class="exp">{exp_list(lang, 4)}</ul></div>
<div class="box reveal"><h3>{e(t['skills_h'])}</h3><ul class="tags">{skills}</ul></div>
<div class="box reveal"><h3>{e(t['edu_h'])}</h3><ul class="exp">{edu_list(lang)}</ul><h3 class="mt">{e(t['langs_h'])}</h3><p class="plain">{e(t['langs_v'])}</p></div>
</div>
</section>

<section class="light-band sec" id="articoli" data-modes="t">
<div class="wrap section">
<p class="eyebrow">{e(t['art_eyebrow'])}</p>
<h2>{e(t['art_h'])}</h2>
<p class="intro">{e(t['art_p'])}</p>
<div class="articles" data-lang="{lang}" data-empty="{e(t['art_empty'])}" data-src="{FEED}"></div>
<p class="more"><a href="{NEWS_URL[lang]}">{'Tutte le news' if lang == 'it' else 'All news'} →</a></p>
</div>
</section>

<section class="wrap section sec" id="faq" data-modes="ct">
<p class="eyebrow">{e(L['faq_eyebrow'])}</p>
<h2>{e(L['faq_h'])}</h2>
<div class="faq">{faq}</div>
</section>

<section class="accent-band sec" id="contatti" data-modes="crt">
<div class="wrap section contact">
<div class="contact-text"><h2>{e(t['ct_h'])}</h2><p>{e(t['ct_p'])}</p><p><a class="btn btn-light" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></p></div>
<form class="form" name="contatti" method="POST" action="{t['thanks']}" data-netlify="true" netlify-honeypot="bot-field">
<input type="hidden" name="form-name" value="contatti">
<input type="hidden" name="lingua" value="{lang}">
<p class="hp"><label>Non compilare <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
<fieldset><legend>{e(t['ct_reason'])}</legend><div class="radios">{reasons}</div></fieldset>
<div class="row">
<label>{e(t['f_name'])}<input type="text" name="nome" required autocomplete="name"></label>
<label>{e(t['f_email'])}<input type="email" name="email" required autocomplete="email"></label>
</div>
<label>{e(t['f_msg'])}<textarea name="messaggio" rows="5" required></textarea></label>
<p class="small">{e(fp[0])}<a href="{t['privacy']}">{e(fp[1])}</a>{e(fp[2])}</p>
<button class="btn btn-dark" type="submit">{e(t['f_send'])}</button>
</form>
</div>
</section>
</main>
{footer(lang)}
<script type="application/json" id="pdata">{json.dumps(proj_data(lang), ensure_ascii=False).replace("</", "<\\/")}</script>
<script type="application/ld+json">{person_ld(lang)}</script>
<script src="/js/main.js" defer></script>
</body>
</html>
"""


def cv_page(lang):
    t = T[lang]
    dl = "".join(f'<a class="btn {"btn-dark" if i == 0 else "btn-line"}" href="{h}" download>{e(l)}</a>' for i, (h, l) in enumerate(t["cv_dl"]))
    skills = "".join(f"<li>{e(s)}</li>" for s in t["skills"])
    return f"""{head(lang, 'cv', t['cv_title'], t['cv_desc'])}
<body>
<a class="skip" href="#main">{e(t['skip'])}</a>
{header(lang, 'cv')}
<main id="main" class="wrap section page cv">
<p class="eyebrow">CV</p>
<h1 class="h1">Martino Cicerani</h1>
<p class="lead">{e(t['cv_role'])}</p>
<p class="btns">{dl}<a class="btn btn-line" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></p>
<div class="cv-grid">
<div>
<h2>{e(t['cv_profile_h'])}</h2>
<p class="plain">{e(t['prof_p'])}</p>
<h2>{e(t['exp_h'])}</h2>
<ul class="exp">{exp_list(lang)}</ul>
</div>
<aside>
<picture class="portrait"><source srcset="/assets/martino-ritratto.webp" type="image/webp"><img src="/assets/martino-ritratto.jpg" width="600" height="800" loading="lazy" alt="{e(ALT[lang])}"></picture>
<div class="box"><h3>{e(t['skills_h'])}</h3><ul class="tags">{skills}</ul></div>
<div class="box"><h3>{e(t['edu_h'])}</h3><ul class="exp">{edu_list(lang)}</ul><h3 class="mt">{e(t['langs_h'])}</h3><p class="plain">{e(t['langs_v'])}</p></div>
<p><a class="btn btn-accent" href="{t['root']}?view=r#progetti">{e(t['cv_portfolio'])} →</a></p>
</aside>
</div>
</main>
{footer(lang)}
<script type="application/ld+json">{person_ld(lang)}</script>
</body>
</html>
"""


def legal_page(lang, key, data):
    t = T[lang]
    title, sections = data[lang]
    body = "".join(
        f"<h2>{e(h)}</h2>" + "".join(f"<p>{p.format(email=EMAIL)}</p>" for p in ps) for h, ps in sections)
    upd = ("Ultimo aggiornamento: " if lang == "it" else "Last updated: ") + legal.UPDATED[lang]
    return f"""{head(lang, key, title + ' — Martino Cicerani', title)}
<body>
<a class="skip" href="#main">{e(t['skip'])}</a>
{header(lang, key)}
<main id="main" class="wrap section page legal">
<h1 class="h1">{e(title)}</h1>
<p class="small">{e(upd)}</p>
{body}
</main>
{footer(lang)}
</body>
</html>
"""


def news_page(lang):
    n = NEWS[lang]
    return f"""{head(lang, 'news', n['title'], n['desc'])}
<body>
<a class="skip" href="#main">{e(T[lang]['skip'])}</a>
{header(lang, 'news')}
<main id="main" class="wrap section news-page">
<p class="eyebrow">martinocicerani.com</p>
<h1 class="h1">{e(n['h'])}</h1>
<p class="intro">{e(n['p'])}</p>
<ol class="news-all" data-lang="{lang}" data-src="{FEED}" data-empty="{e(n['empty'])}" data-read="{e(n['read'])}"></ol>
</main>
{footer(lang)}
<script src="/js/main.js" defer></script>
</body>
</html>
"""


def thanks_page(lang):
    t = T[lang]
    return f"""{head(lang, 'thanks', t['thanks_h'] + ' — Martino Cicerani', t['thanks_p'], noindex=True)}
<body>
{header(lang, 'thanks')}
<main id="main" class="wrap section thanks"><h1 class="h1">{e(t['thanks_h'])}</h1><p class="lead">{e(t['thanks_p'])}</p><p><a class="btn btn-dark" href="{t['root']}">{e(t['back'])}</a></p></main>
{footer(lang)}
</body>
</html>
"""


def sitemap():
    urls = []
    for key in ("home", "cv", "privacy", "cookie"):
        alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{PAGES[key][l]}"/>' for l in ("it", "en"))
        for l in ("it", "en"):
            urls.append(f"  <url><loc>{SITE}{PAGES[key][l]}</loc>{alts}</url>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")


def write(rel, s):
    p = os.path.join(ROOT, rel.lstrip("/"))
    if p.endswith("/"):
        p += "index.html"
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)


if __name__ == "__main__":
    for lang in ("it", "en"):
        write(PAGES["home"][lang], home(lang))
        write(PAGES["cv"][lang], cv_page(lang))
        write(PAGES["privacy"][lang], legal_page(lang, "privacy", legal.PRIVACY))
        write(PAGES["cookie"][lang], legal_page(lang, "cookie", legal.COOKIE))
        write(PAGES["thanks"][lang], thanks_page(lang))
    write("sitemap.xml", sitemap())
    print("ok")
