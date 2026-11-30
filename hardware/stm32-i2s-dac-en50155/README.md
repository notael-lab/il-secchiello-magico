# Scheda audio I2S per applicazioni ferroviarie (EN 50155)

Schema elettrico: STM32F103RCT6 + DAC PCM5102A-Q1 (I2S), ingresso 24 VDC isolato secondo EN 50155, porta USB 2.0 di manutenzione e LED di diagnostica.

## File

| File | Contenuto |
|---|---|
| `STM32_I2S_DAC_EN50155.sch` | Schema in formato **EAGLE XML 9.x**, 4 fogli, con libreria incorporata, da importare in Altium |
| `STM32_I2S_DAC_EN50155.pdf` | Anteprima A3: copertina con schema a blocchi, 4 fogli di schema, note EN 50155, assegnazione pin e BOM |
| `STM32_I2S_DAC_EN50155_BOM.csv` | Distinta materiali (separatore `;`) |
| `STM32_I2S_DAC_EN50155_netlist.txt` | Netlist di riferimento, per verificare l'import |
| `gen/` | Generatore Python: `python3 gen/build.py` rigenera tutti i file (serve `reportlab`) |

## Import in Altium Designer

1. Apri **File » Import Wizard » EAGLE Projects and Design Files** e seleziona il file `.sch`.
2. Imposta **Project » Project Options » Options » Net Identifier Scope = Global**: i collegamenti tra i fogli usano etichette di net con lo stesso nome.
3. Esegui **Validate PCB Project** e confronta il risultato con `STM32_I2S_DAC_EN50155_netlist.txt`.

I parametri MPN, COSTRUTTORE e DESCRIZIONE sono già associati a ogni componente. I footprint sono **preliminari** e vanno sostituiti con quelli validati della libreria aziendale.

## Nota sul microcontrollore

Lo STM32F101 (Access line) non ha né la periferica I2S né l'USB. Per questo lo schema usa lo STM32F103RCT6, che ha lo stesso package LQFP64 ed è compatibile pin a pin con lo STM32F101RC.
