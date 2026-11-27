# martinocicerani.com

Sito personale di Martino Cicerani: portfolio, servizi, articoli, contatti. Bilingue IT (`/`) ed EN (`/en/`).

- **Hosting:** Netlify, deploy automatico a ogni push su `main`.
- **Contenuti:** testi e progetti stanno in `tools/build.py`. Netlify lo esegue a ogni deploy e genera `index.html`, `en/`, `grazie/`. In locale: `python3 tools/build.py`.
- **Articoli:** `data/articoli.json` (lista di `{date, lang, title, summary, url}`), pensato per essere aggiornato dall'agente di pubblicazione.
- **Contatti:** modulo gestito da Netlify Forms (nome form `contatti`).
