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
| `gen/` | Generatori Python: `python3 gen/build.py` (schema) e `python3 gen/build_pcb.py [--reuse]` (PCB). Servono `reportlab`, `numpy`, `scipy`, `shapely` |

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
