#ifndef TONE_H
#define TONE_H
#include <stdint.h>

#define TONE_FRAMES   375u      /* 8 ms a 46875 Hz: frequenze multiple di 125 Hz periodiche nel buffer */
#define TONE_STEP_HZ  125u
#define TONE_FMAX_HZ  20000u

/* Riempie buf[2*TONE_FRAMES] (L, R interlacciati) con due sinusoidi.
 * fl, fr in Hz (0 = silenzio), multipli di TONE_STEP_HZ * fs / 46875; level_db <= 0 (dBFS).
 * Ritorna 0 se ok, -1 parametri non validi. */
int tone_fill(int16_t *buf, uint32_t fs_hz, uint32_t fl, uint32_t fr, int level_db);

#endif
