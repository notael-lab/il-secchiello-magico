# Il Secchiello Magico 🪣

Web app per colorare, pensata per bambini dai 3 ai 5 anni.

- **5 temi**: Animali, Mare, Veicoli, Giardino, Spazio
- **10 disegni per tema** (50 in totale), con linee spesse e zone grandi
- **Un solo strumento, il secchiello**: si sceglie un colore e si tocca una zona, che si riempie con un'animazione
- **17 colori + Arcobaleno**, un colore speciale che riempie la zona con una sfumatura
- Ogni colore ha la sua nota musicale e ogni riempimento ha un suono (si possono spegnere dalla home)
- Tasto **Annulla**, **Ricomincia** (con conferma ✔/✖), **Salva** (scarica il PNG, oppure apre la condivisione su tablet/telefono) e **Disegno successivo**
- Salvataggio automatico: i disegni restano colorati quando si torna indietro, e nella galleria compaiono con una stellina
- Funziona su tablet, telefono e computer, in verticale e in orizzontale; si installa come app (PWA) e funziona anche offline

Non ci sono testi da leggere: icone grandi e colori bastano per usarla.

## Grafica

- Font arrotondato **Fredoka**, incluso nel progetto
- Illustrazioni dei temi disegnate su misura in SVG, nello stesso stile dei disegni da colorare (niente emoji, che cambiano da un dispositivo all'altro)
- Tavolozza armonizzata; ogni tema ha il suo colore, ripreso nella galleria e nella cornice del foglio
- Pulsanti con un colore per funzione (annulla giallo, cancella rosso, salva verde, avanti blu), così si riconoscono senza leggere

## Crediti

Il font Fredoka è distribuito con licenza SIL Open Font License 1.1 (vedi `fonts/OFL.txt`).

## Avvio

È un sito statico senza dipendenze. Basta servirlo da una cartella qualsiasi:

```bash
python3 -m http.server 8000
# poi apri http://localhost:8000
```

Si può pubblicare così com'è su GitHub Pages, Netlify o qualunque hosting statico.

## Struttura

| File | Contenuto |
|------|-----------|
| `index.html` | Le tre schermate (temi, galleria, colora) e le icone |
| `css/style.css` | Grafica e layout adattivo |
| `js/drawings.js` | I 50 disegni in SVG, divisi per tema |
| `js/app.js` | Navigazione, secchiello (riempimento a scansione), annulla, salvataggi e suoni |
| `sw.js`, `manifest.webmanifest`, `icon.svg` | Installazione come app e uso offline |
| `fonts/` | Font Fredoka (incluso per l'uso offline) |

## Aggiungere un disegno

In `js/drawings.js` ogni disegno è un frammento SVG in un riquadro 400×400.
Le forme sono bianche e quelle scritte dopo coprono quelle prima: ogni zona chiusa diventa un'area da colorare.
Si usa `class="l"` per le linee senza riempimento (bocche, baffi) e `fill="#222"` per le parti scure che non si colorano (occhi, nasi).
