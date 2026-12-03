# Collaudo HW-AUD

La procedura di collaudo è il documento `../STM32_I2S_DAC_EN50155_COLLAUDO.pdf` (HW-AUD-004). Contiene la sequenza delle fasi, i limiti, la sicurezza, la strumentazione, i disegni dei cablaggi di collaudo e il modulo manuale. Il documento si rigenera con `python3 ../gen/build_collaudo.py`.

## Contenuto

| Cartella | Contenuto |
|---|---|
| `firmware/` | Firmware di collaudo bare-metal per STM32F103RCT6. Fornisce: USB CDC, toni I2S verso il PCM5102A, misure ADC, LED, mute, watchdog e record di collaudo in flash. |
| `firmware/build/` | Immagini già compilate: `hwaud_testfw.elf`, `.hex` e `.bin`. |
| `pc/` | Software di collaudo in Python: `collaudo.py`, i limiti in `limiti.json` e la configurazione della stazione in `stazione_esempio.json`. |
| `pc/esempi/` | Verbale di esempio, generato in simulazione. |

## Firmware

```
cd firmware
make          # serve arm-none-eabi-gcc; produce build/hwaud_testfw.elf/.hex/.bin
make flash    # programmazione con OpenOCD e ST-LINK
make sim      # interprete dei comandi compilato per PC (usato da --sim)
make test     # verifica del generatore di toni e del protocollo sul simulatore
```

Il protocollo è ASCII: una riga per comando, a 115200 baud (il valore è ignorato dalla CDC). La risposta è `OK ...` oppure `ERR ...`. La tabella completa dei comandi è al capitolo 8 della procedura; il comando `HELP` la riporta anche sulla porta.

## Software PC

```
cd pc
pip install -r requirements.txt
cp stazione_esempio.json banco1.json      # impostare alimentatore, scheda audio e programmatore
python3 collaudo.py --sn 24001 --operatore Rossi --stadio scheda --stazione banco1.json
python3 collaudo.py --sn 24001 --operatore Rossi --stadio finale --stazione banco1.json
python3 collaudo.py --sn SIM-1 --operatore prova --stadio completo --sim --auto   # simulazione
```

Opzioni:
- `--fasi B,F`: esegue solo le fasi indicate.
- `--continua`: non si ferma al primo errore (solo per diagnosi).
- `--rdp`: attiva la protezione in lettura dopo la fase Z.

I verbali PDF e JSON sono scritti in `verbali/`.

## Limiti e stato

- Il firmware è compilato, ma è stato verificato solo nel simulatore (protocollo e generatore di toni). La prima esecuzione su una scheda reale serve a convalidare i punti seguenti:
  - USB;
  - I2S/DMA;
  - ADC.
- Le tensioni e le durate delle prove di isolamento (500 VDC e 500 Vrms) sono da confermare con la specifica del cliente e con le edizioni applicabili di EN 50155 e EN 50124-1.
- Il VID:PID 0483:5740 è quello di esempio di ST e va usato solo per il collaudo interno.
- I limiti di corrente sono stime di progetto. Vanno riesaminati con i dati dei primi 10 esemplari.
