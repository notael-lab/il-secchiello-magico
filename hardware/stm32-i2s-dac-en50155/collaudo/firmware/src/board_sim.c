/* Scheda simulata per provare il protocollo sul PC (make sim). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/time.h>
#include "board.h"

static int mute, leds[LED_COUNT];
static uint32_t rst_flags = 0x3;
static char nv[64];
static int nv_len = -1;

void board_init(void) {}
uint32_t board_millis(void)
{
    struct timeval tv;
    gettimeofday(&tv, NULL);
    return (uint32_t)(tv.tv_sec * 1000 + tv.tv_usec / 1000);
}
void board_led(int led, int on) { if (led >= 0 && led < LED_COUNT) leds[led] = on; }
void board_mute(int m) { mute = m; }
int board_get_mute(void) { return mute; }
uint32_t board_fs_hz(void) { return 46875; }
void board_audio_start(const int16_t *buf, uint32_t frames) { (void)buf; (void)frames; }
void board_audio_stop(void) {}
int board_vbus(void) { return 1; }
int board_vdda_mv(void) { return 3296 + rand() % 9; }
int board_v5_mv(void) { return 4985 + rand() % 31; }
int board_temp_dc(void) { return 300 + rand() % 20; }
void board_uid(uint32_t uid[3]) { uid[0] = 0x31323334; uid[1] = 0x0A0B0C0D; uid[2] = 0x00510047; }
uint32_t board_sysclk_hz(void) { return 72000000; }
int board_hse_ok(void) { return 1; }
uint32_t board_reset_flags(void) { return rst_flags; }
int board_ram_test(void) { return 0; }
uint32_t board_flash_kb(void) { return 256; }
int board_nv_write(const char *s) { strncpy(nv, s, sizeof nv - 1); nv_len = (int)strlen(nv); return 0; }
int board_nv_read(char *s, int max) { if (nv_len < 0) return -1; strncpy(s, nv, max - 1); s[max - 1] = 0; return nv_len; }
void board_reset(void) { fprintf(stderr, "[sim] reset\n"); rst_flags = 1u << 2; }
void board_watchdog_test(void) { fprintf(stderr, "[sim] reset da watchdog\n"); rst_flags = 1u << 3; }
int board_usb_configured(void) { return 1; }
