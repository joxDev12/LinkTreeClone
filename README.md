# Linktree Clone

Replica responsive della **homepage promozionale di Linktree**, realizzata come esercizio frontend. Riproduce il menu mobile, le sezioni prodotto, i caroselli e le testimonianze. I pulsanti di accesso e registrazione sono dimostrativi: non ci sono account, backend o profili link-in-bio da creare. Non è un sito ufficiale Linktree.

[Guarda la demo su Vercel](https://link-tree-clone-two.vercel.app/)

## Stack

- HTML statico per la struttura della pagina
- Sass (SCSS) per tema, layout e stili delle singole sezioni
- Bootstrap 5 per griglia, utilità responsive e componenti interattivi
- Node.js e npm per la build; nessun framework JavaScript applicativo

## Avvio in locale

Con Node.js 24 e npm:

```bash
npm ci
npm run build
```

Per servire il sito in locale, con Python 3:

```bash
python3 -m http.server 8000 --directory src/dist
```

Apri [localhost:8000](http://localhost:8000). Dopo la prima build, usa `npm run watch-css` per ricompilare lo SCSS mentre lo modifichi. Esegui di nuovo `npm run build` se modifichi gli asset.

## Struttura

- `src/dist/index.html`: sorgente HTML e pagina iniziale del sito.
- `src/scss/`: tema Bootstrap e stili della landing page.
- `src/assets/`: immagini e altri asset locali.
- `scripts/copy-assets.js`: copia gli asset e il bundle JavaScript di Bootstrap nella cartella pubblicata.

Vercel installa le versioni bloccate in `package-lock.json`, esegue la stessa build locale e pubblica `src/dist/`. CSS, asset copiati e dipendenze installate non vanno aggiunti a Git.

## Marchi e risorse visive

Il design di riferimento è la [homepage di Linktree](https://linktr.ee/). La demo riutilizza elementi visivi e marchi di terzi e carica alcune immagini dai CDN di Linktree; Bootstrap, Font Awesome e i font sono dipendenze esterne. La provenienza e le condizioni di riutilizzo di tutte le immagini locali non sono documentate: non presumere che siano liberamente riutilizzabili.

**Autore:** [Giorgio Gambelli (joxDev12)](https://github.com/joxDev12)
