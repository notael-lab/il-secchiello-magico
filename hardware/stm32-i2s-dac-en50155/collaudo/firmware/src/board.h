/* Interfaccia hardware del firmware di collaudo.
 * Implementata da board_stm32.c (scheda reale) e da board_sim.c (simulazione su PC). */
#ifndef BOARD_H
#define BOARD_H
#include <stdint.h>

enum { LED_RUN = 0, LED_ERR, LED_AUDIO, LED_USB, LED_COUNT };

void     board_init(void);
uint32_t board_millis(void);
void     board_led(int led, int on);
void     board_mute(int mute);               /* 1 = DAC in mute (XSMT basso) */
int      board_get_mute(void);
uint32_t board_fs_hz(void);                  /* frequenza di campionamento effettiva */
void     board_audio_start(const int16_t *buf, uint32_t frames);   /* buffer stereo circolare */
void     board_audio_stop(void);
int      board_vbus(void);
/* misure in mV / decimi di grado */
int      board_vdda_mv(void);
int      board_v5_mv(void);
int      board_temp_dc(void);
void     board_uid(uint32_t uid[3]);
uint32_t board_sysclk_hz(void);
int      board_hse_ok(void);
uint32_t board_reset_flags(void);            /* bit: 0 PIN, 1 POR, 2 SW, 3 IWDG, 4 WWDG, 5 LPWR */
int      board_ram_test(void);               /* 0 = ok */
uint32_t board_flash_kb(void);
int      board_nv_write(const char *s);      /* stringa in pagina flash dedicata, 0 = ok */
int      board_nv_read(char *s, int max);    /* lunghezza, -1 se vuota */
void     board_reset(void);
void     board_watchdog_test(void);          /* avvia IWDG ~100 ms e smette di rinfrescarlo */
int      board_usb_configured(void);

#endif
