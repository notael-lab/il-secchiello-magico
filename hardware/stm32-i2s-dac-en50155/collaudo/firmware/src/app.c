/* Interprete dei comandi del firmware di collaudo (protocollo ASCII a righe, vedi README).
 * Codice portabile: gira sulla scheda e, per la simulazione, sul PC. */
#include <stdint.h>
#include <string.h>
#include "app.h"
#include "board.h"
#include "tone.h"

#define LINE_MAX 96

static char line[LINE_MAX + 1];
static size_t line_len;
static int line_overflow;
static int16_t audio_buf[2 * TONE_FRAMES];
static struct { uint32_t fl, fr; int level; int on; } tone;
static int led_manual;
static int selftest_failed;
static uint32_t reset_at;     /* 0 = nessun reset pendente */
static int wdt_pending;
static uint32_t last_blink;
static int blink;

/* ------------------------------------------------------------------ uscita */
static void out_str(const char *s) { app_out(s, strlen(s)); }

static char *fmt_u(char *p, uint32_t v)
{
    char t[11];
    int n = 0;
    do { t[n++] = (char)('0' + v % 10); v /= 10; } while (v);
    while (n) *p++ = t[--n];
    *p = 0;
    return p;
}

static char *fmt_i(char *p, int32_t v)
{
    if (v < 0) { *p++ = '-'; return fmt_u(p, (uint32_t)(-v)); }
    return fmt_u(p, (uint32_t)v);
}

static char *fmt_hex(char *p, uint32_t v, int digits)
{
    static const char hx[] = "0123456789ABCDEF";
    for (int i = digits - 1; i >= 0; i--) *p++ = hx[(v >> (4 * i)) & 0xF];
    *p = 0;
    return p;
}

static char *cat(char *p, const char *s)
{
    while (*s) *p++ = *s++;
    *p = 0;
    return p;
}

static char *kv_i(char *p, const char *k, int32_t v)
{
    p = cat(p, " ");
    p = cat(p, k);
    p = cat(p, "=");
    return fmt_i(p, v);
}

/* ------------------------------------------------------------------ parsing */
static int parse_int(const char **s, int32_t *v)
{
    const char *p = *s;
    while (*p == ' ') p++;
    int neg = 0;
    if (*p == '-' || *p == '+') { neg = (*p == '-'); p++; }
    if (*p < '0' || *p > '9') return -1;
    int32_t x = 0;
    while (*p >= '0' && *p <= '9') {
        if (x > 100000000) return -1;
        x = x * 10 + (*p++ - '0');
    }
    if (*p && *p != ' ') return -1;
    *v = neg ? -x : x;
    *s = p;
    return 0;
}

static const char *word(const char *s, char *w, size_t max)
{
    while (*s == ' ') s++;
    size_t n = 0;
    while (*s && *s != ' ') {
        char c = *s++;
        if (c >= 'a' && c <= 'z') c = (char)(c - 32);
        if (n < max - 1) w[n++] = c;
    }
    w[n] = 0;
    return s;
}

static int at_end(const char *s)
{
    while (*s == ' ') s++;
    return *s == 0;
}

/* ------------------------------------------------------------------ funzioni */
static int apply_tone(uint32_t fl, uint32_t fr, int level)
{
    if (tone_fill(audio_buf, board_fs_hz(), fl, fr, level)) return -1;
    board_audio_stop();
    tone.fl = fl;
    tone.fr = fr;
    tone.level = level;
    tone.on = (fl || fr);
    board_audio_start(audio_buf, TONE_FRAMES);   /* anche a silenzio: clock I2S sempre presenti */
    return 0;
}

static int selftest(char *p)
{
    int vdda = board_vdda_mv(), v5 = board_v5_mv(), t = board_temp_dc();
    struct { const char *k; int ok; } r[] = {
        {"HSE", board_hse_ok()},
        {"VDDA", vdda >= 3000 && vdda <= 3600},
        {"V5", v5 >= 4600 && v5 <= 5400},
        {"RAM", board_ram_test() == 0},
        {"TEMP", t >= -400 && t <= 1050},
        {"FLASH", board_flash_kb() >= 256},
    };
    int all = 1;
    for (unsigned i = 0; i < sizeof r / sizeof r[0]; i++) {
        p = cat(p, " ");
        p = cat(p, r[i].k);
        p = cat(p, r[i].ok ? "=PASS" : "=FAIL");
        all &= r[i].ok;
    }
    cat(p, all ? " RESULT=PASS" : " RESULT=FAIL");
    selftest_failed = !all;
    return all;
}

static void reply_err(const char *msg)
{
    out_str("ERR ");
    out_str(msg);
    out_str("\r\n");
}

static void exec(const char *s)
{
    char cmd[16], arg[16];
    char out[200];
    char *p = cat(out, "OK");
    int32_t a, b, c;

    s = word(s, cmd, sizeof cmd);
    if (!cmd[0]) return;

    if (!strcmp(cmd, "HELP")) {
        cat(p, " ID? RST? MEAS? VBUS? LED <RUN|ERR|AUDIO|USB|ALL|AUTO> [0|1] TONE <fl> <fr> <dB> TONE? STOP"
               " MUTE <0|1> SELFTEST NV <testo> NV? WDTEST RESET");
    } else if (!strcmp(cmd, "ID?")) {
        uint32_t uid[3];
        board_uid(uid);
        p = cat(p, " " FW_NAME " " FW_VERSION " UID=");
        for (int i = 2; i >= 0; i--) p = fmt_hex(p, uid[i], 8);
        p = kv_i(p, "FLASH", (int32_t)board_flash_kb());
        p = kv_i(p, "SYSCLK", (int32_t)board_sysclk_hz());
        p = kv_i(p, "HSE", board_hse_ok());
        p = kv_i(p, "FS", (int32_t)board_fs_hz());
    } else if (!strcmp(cmd, "RST?")) {
        static const char *n[] = {"PIN", "POR", "SW", "IWDG", "WWDG", "LPWR"};
        uint32_t f = board_reset_flags();
        p = cat(p, " FLAGS=");
        int first = 1;
        for (int i = 0; i < 6; i++)
            if (f & (1u << i)) { if (!first) p = cat(p, ","); p = cat(p, n[i]); first = 0; }
        if (first) cat(p, "NONE");
    } else if (!strcmp(cmd, "MEAS?")) {
        p = kv_i(p, "V5", board_v5_mv());
        p = kv_i(p, "VDDA", board_vdda_mv());
        kv_i(p, "TEMP", board_temp_dc());
    } else if (!strcmp(cmd, "VBUS?")) {
        kv_i(p, "VBUS", board_vbus());
    } else if (!strcmp(cmd, "LED")) {
        s = word(s, arg, sizeof arg);
        if (!strcmp(arg, "AUTO") && at_end(s)) {
            led_manual = 0;
        } else {
            static const char *n[] = {"RUN", "ERR", "AUDIO", "USB", "ALL"};
            int idx = -1;
            for (int i = 0; i < 5; i++) if (!strcmp(arg, n[i])) idx = i;
            if (idx < 0 || parse_int(&s, &a) || (a != 0 && a != 1) || !at_end(s)) { reply_err("PARAM"); return; }
            led_manual = 1;
            for (int i = 0; i < LED_COUNT; i++)
                if (idx == 4 || idx == i) board_led(i, (int)a);
        }
    } else if (!strcmp(cmd, "TONE")) {
        if (parse_int(&s, &a) || parse_int(&s, &b) || parse_int(&s, &c) || !at_end(s) || a < 0 || b < 0) {
            reply_err("PARAM");
            return;
        }
        if (apply_tone((uint32_t)a, (uint32_t)b, (int)c)) { reply_err("TONE fuori range (multipli di 125 Hz, 0...-100 dB)"); return; }
        kv_i(p, "FS", (int32_t)board_fs_hz());
    } else if (!strcmp(cmd, "TONE?")) {
        p = kv_i(p, "FL", (int32_t)tone.fl);
        p = kv_i(p, "FR", (int32_t)tone.fr);
        p = kv_i(p, "LEVEL", tone.level);
        p = kv_i(p, "MUTE", board_get_mute());
        kv_i(p, "ON", tone.on);
    } else if (!strcmp(cmd, "STOP") && at_end(s)) {
        apply_tone(0, 0, 0);
    } else if (!strcmp(cmd, "MUTE")) {
        if (parse_int(&s, &a) || (a != 0 && a != 1) || !at_end(s)) { reply_err("PARAM"); return; }
        board_mute((int)a);
    } else if (!strcmp(cmd, "SELFTEST") && at_end(s)) {
        selftest(p);
    } else if (!strcmp(cmd, "NV")) {
        while (*s == ' ') s++;
        if (!*s || strlen(s) > 63) { reply_err("PARAM"); return; }
        if (board_nv_write(s)) { reply_err("FLASH"); return; }
    } else if (!strcmp(cmd, "NV?")) {
        char nv[64];
        p = cat(p, " NV=");
        if (board_nv_read(nv, sizeof nv) < 0) cat(p, "");
        else cat(p, nv);
    } else if (!strcmp(cmd, "WDTEST") && at_end(s)) {
        wdt_pending = 1;
        reset_at = board_millis() + 50;
    } else if (!strcmp(cmd, "RESET") && at_end(s)) {
        reset_at = board_millis() + 50;
    } else {
        reply_err("COMANDO");
        return;
    }
    out_str(out);
    out_str("\r\n");
}

/* ------------------------------------------------------------------ interfaccia */
void app_init(void)
{
    line_len = 0;
    board_mute(0);
    apply_tone(0, 0, 0);
}

void app_rx(const char *data, size_t n)
{
    for (size_t i = 0; i < n; i++) {
        char ch = data[i];
        if (ch == '\r') continue;
        if (ch == '\n') {
            line[line_len] = 0;
            if (line_overflow) reply_err("RIGA TROPPO LUNGA");
            else exec(line);
            line_len = 0;
            line_overflow = 0;
        } else if (line_len < LINE_MAX) {
            line[line_len++] = ch;
        } else {
            line_overflow = 1;
        }
    }
}

void app_poll(void)
{
    uint32_t now = board_millis();
    if (reset_at && (int32_t)(now - reset_at) >= 0) {
        reset_at = 0;
        if (wdt_pending) board_watchdog_test();
        else board_reset();
    }
    if (!led_manual) {
        if (now - last_blink >= 500) {
            last_blink = now;
            blink = !blink;
            board_led(LED_RUN, blink);
        }
        board_led(LED_ERR, selftest_failed);
        board_led(LED_AUDIO, tone.on && !board_get_mute());
        board_led(LED_USB, board_usb_configured());
    }
}
