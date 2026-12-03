# Scheda audio I2S per applicazioni ferroviarie (EN 50155)

Schema elettrico: STM32F103RCT6 + DAC PCM5102A-Q1 (I2S), ingresso 24 VDC isolato secondo EN 50155, porta USB 2.0 di manutenzione e LED di diagnostica.

## File

| File | Contenuto |
|---|---|
| `STM32_I2S_DAC_EN50155.sch` | Schema in formato **EAGLE XML 9.x**, 4 fogli, con libreria incorporata, da importare in Altium |
| `STM32_I2S_DAC_EN50155.pdf` | Anteprima A3: copertina con schema a blocchi, 4 fogli di schema, note EN 50155, assegnazione pin e BOM |
| `STM32_I2S_DAC_EN50155_BOM.csv` | Distinta materiali (separatore `;`) |
| `STM32_I2S_DAC_EN50155_netlist.txt` | Netlist di riferimento, per verificare l'import |
| `STM32_I2S_DAC_EN50155.brd` | Layout PCB 100x100 mm, 4 layer, formato **EAGLE XML** (da importare in Altium insieme al `.sch`) |
| `STM32_I2S_DAC_EN50155_PCB.pdf` | Anteprima del layout: riepilogo, vista composita, L1-L4, assemblaggio, mappa di isolamento |
| `STM32_I2S_DAC_EN50155_routing.json` | Piste e via del routing (per rigenerare senza rifare il routing) |
| `STM32_I2S_DAC_EN50155_MECC.pdf` | Tavole meccaniche del contenitore IP67 (7 fogli A3) |
| `STM32_I2S_DAC_EN50155_CORPO.step`, `_COPERCHIO.step` | Modelli 3D del corpo e del coperchio, per la produzione |
| `STM32_I2S_DAC_EN50155_ASSIEME.step` | Assieme 3D completo: contenitore, scheda semplificata, connettori, light pipe, viti |
| `STM32_I2S_DAC_EN50155_COLLAUDO.pdf` | Procedura di collaudo HW-AUD-004: programmazione, isolamento, prova funzionale, tenuta, cablaggi di collaudo |
| `collaudo/` | Firmware di collaudo, software PC di collaudo, verbale di esempio (vedi `collaudo/README.md`) |
| `gen/` | Generatori Python: `python3 gen/build.py` (schema), `python3 gen/build_pcb.py [--reuse]` (PCB) e `python3 gen/build_mech.py` (meccanica), `python3 gen/build_collaudo.py` (procedura di collaudo). Servono `reportlab`, `numpy`, `scipy`, `shapely` e, per la meccanica, `cadquery` |

## Import in Altium Designer

1. Apri **File » Import Wizard » EAGLE Projects and Design Files** e seleziona il file `.sch`.
2. Imposta **Project » Project Options » Options » Net Identifier Scope = Global**: i collegamenti tra i fogli usano etichette di net con lo stesso nome.
3. Esegui **Validate PCB Project** e confronta il risultato con `STM32_I2S_DAC_EN50155_netlist.txt`.

I parametri MPN, COSTRUTTORE e DESCRIZIONE sono già associati a ogni componente. I footprint sono **preliminari** e vanno sostituiti con quelli validati della libreria aziendale.

## Nota sul microcontrollore

Lo STM32F101 (Access line) non ha né la periferica I2S né l'USB. Per questo lo schema usa lo STM32F103RCT6, che ha lo stesso package LQFP64 ed è compatibile pin a pin con lo STM32F101RC.

## Layout PCB

- Scheda 100 x 100 mm, spessore 1,6 mm, 4 layer:
  - L1: segnali e componenti
  - L2: piano GND / VIN_RTN
  - L3: piano +3V3 / VIN_FILT
  - L4: segnali
- Isolamento secondo EN 50124-1, con tre domini e barriere senza rame su tutti i layer:
  - primario (batteria 24 V) / secondario (logica): ≥ 5 mm
  - primario / PE: ≥ 4 mm
  - secondario / PE: ≥ 2 mm
- Le barriere sono attraversate solo dal DC/DC isolato U1 e dai componenti Y2 / 2512.
- Il PE arriva solo dal foro metallizzato MH1. Gli altri 3 fori M3 sono non metallizzati.
- Il routing è stato fatto con un router a griglia scritto per questo progetto. La verifica DRC è stata fatta con geometria esatta e non trova errori: distanze, isolamento, connettività e bordo.
- In Altium importa insieme `.sch` e `.brd` con l'Import Wizard EAGLE. Poi ricalcola i polygon pour e riesegui il DRC con le regole aziendali.

## Contenitore IP67

- Corpo e coperchio in EN AW-6082 T6 fresati dal pieno.
  - Corpo: 170 x 180 x 46 mm, con due flange di fissaggio. Ingombro totale 210 x 180 x 54 mm.
  - Finitura: conversione al Cr(III) e verniciatura a polvere RAL 7035 all'esterno.
- Tenuta IP67 (EN 60529):
  - cordone in silicone da 2,5 mm in una cava del coperchio, compresso al 26 %, con battuta metallo su metallo;
  - 16 viti M4 fuori dalla guarnizione, in fori ciechi;
  - connettori con O-ring sulla faccia esterna;
  - valvola di compensazione a membrana ePTFE.
- Connettori a pannello:
  - X1: M12 cod. A 4 poli maschio, 24 VDC + PE;
  - X2: M12 cod. A 5 poli femmina schermato, uscita audio;
  - X3: USB-B IP67 con tappo.

  I connettori sono cablati internamente ai morsetti della scheda (fili W1-W4).
- Sei LED portati sul coperchio con light pipe, ciascuno con la sua marcatura: 24V IN, 3V3, RUN, ERR, AUDIO, USB.
- Scheda fissata su 4 distanziali ricavati dal corpo, più un tampone elastico centrale contro le vibrazioni (EN 61373).
  - Il PE arriva tramite MH1 e il distanziale.
  - Il collegamento equipotenziale esterno è il punto M6 sulla flangia (EN 50153).
- Le verifiche sono calcolate dal modello e riportate nel foglio 7:
  - distanze tra il rame del primario e l'involucro;
  - interferenze 3D;
  - guarnizione e viteria;
  - stime termiche e vibrazionali.
- Da completare: i codici costruttore di connettori, valvola e light pipe, e le altezze reali dei componenti.

  Gli STEP si possono importare in Altium per verificare gli ingombri.

## Collaudo

La procedura HW-AUD-004 divide il collaudo in due stadi. Entrambi sono eseguiti dallo stesso software (`collaudo/pc/collaudo.py`).

**Stadio scheda**, a scheda nuda:
- ispezione;
- resistenze e tensioni di alimentazione;
- programmazione SWD del firmware di collaudo;
- prova funzionale.

La prova funzionale verifica:
- USB;
- autotest;
- LED;
- livello, THD+N e diafonia dell'audio;
- mute;
- watchdog;
- funzionamento a 16,8 V e a 30 V.

**Stadio finale**, nel contenitore:
- continuità PE;
- resistenza di isolamento a 500 VDC;
- rigidità dielettrica a 500 Vrms (primario contro secondario + PE);
- prova funzionale ripetuta dai connettori a pannello;
- tenuta a decadimento di pressione;
- scrittura del record di collaudo in flash.

I limiti sono in `collaudo/pc/limiti.json`. Le tabelle della procedura sono generate da questo stesso file.
