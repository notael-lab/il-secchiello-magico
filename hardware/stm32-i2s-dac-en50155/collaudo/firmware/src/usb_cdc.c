/* Dispositivo USB FS CDC-ACM (porta seriale virtuale) per STM32F103, in polling.
 * Endpoint: EP0 controllo 64, EP1 bulk OUT/IN 64 (0x01/0x81), EP2 interrupt IN (0x82, mai usato). */
#include <string.h>
#include "regs.h"
#include "usb_cdc.h"

void board_usb_pullup(int on);

/* VID/PID del CDC di esempio ST: usare solo per il collaudo interno, sostituire con codici propri. */
#define USB_VID 0x0483
#define USB_PID 0x5740

/* ---- registri EPnR */
#define EP_CTR_RX   0x8000u
#define EP_DTOG_RX  0x4000u
#define EP_STAT_RX  0x3000u
#define EP_SETUP    0x0800u
#define EP_TYPE     0x0600u
#define EP_KIND     0x0100u
#define EP_CTR_TX   0x0080u
#define EP_DTOG_TX  0x0040u
#define EP_STAT_TX  0x0030u
#define EP_EA       0x000Fu
#define EP_KEEP     (EP_TYPE | EP_KIND | EP_EA)
#define T_BULK      0x0000u
#define T_CONTROL   0x0200u
#define T_INTERRUPT 0x0600u
#define S_DISABLED  0u
#define S_STALL     1u
#define S_NAK       2u
#define S_VALID     3u

#define ISTR_CTR    0x8000u
#define ISTR_RESET  0x0400u

/* ---- memoria dei pacchetti (indirizzi PMA in byte) */
#define PMA_EP0_RX  64u
#define PMA_EP0_TX  128u
#define PMA_EP1_RX  192u
#define PMA_EP1_TX  256u
#define PMA_EP2_TX  320u
#define BT(ep, off) (*(volatile uint32_t *)(USB_PMA_BASE + 2u * (8u * (ep) + (off))))

/* ---- descrittori */
static const uint8_t dev_desc[18] = {
    18, 1, 0x00, 0x02, 0x02, 0x00, 0x00, 64,
    USB_VID & 0xFF, USB_VID >> 8, USB_PID & 0xFF, USB_PID >> 8,
    0x00, 0x01, 1, 2, 3, 1,
};

static const uint8_t cfg_desc[67] = {
    9, 2, 67, 0, 2, 1, 0, 0xC0, 0,              /* configurazione, self-powered */
    9, 4, 0, 0, 1, 0x02, 0x02, 0x01, 0,         /* interfaccia 0: CDC ACM */
    5, 0x24, 0x00, 0x10, 0x01,                  /* header */
    5, 0x24, 0x01, 0x00, 0x01,                  /* call management */
    4, 0x24, 0x02, 0x02,                        /* ACM */
    5, 0x24, 0x06, 0x00, 0x01,                  /* union */
    7, 5, 0x82, 0x03, 16, 0, 255,               /* EP2 IN interrupt */
    9, 4, 1, 0, 2, 0x0A, 0x00, 0x00, 0,         /* interfaccia 1: dati */
    7, 5, 0x01, 0x02, 64, 0, 0,                 /* EP1 OUT bulk */
    7, 5, 0x81, 0x02, 64, 0, 0,                 /* EP1 IN bulk */
};

static const char *const str_ascii[] = {"HW-AUD", "HW-AUD collaudo (CDC)"};
static uint8_t str_buf[2 + 2 * 32];
static char serial_str[25];

/* ---- stato */
static const uint8_t *ep0_ptr;
static uint16_t ep0_left;
static int ep0_zlp;
static uint8_t pending_addr;
static uint8_t configured;
static uint8_t line_coding[7] = {0x00, 0xC2, 0x01, 0x00, 0, 0, 8};   /* 115200 8N1 */
static uint8_t expect_line_coding;

#define TXQ 1024u
static char txq[TXQ];
static volatile uint32_t txh, txt;
static int tx_busy, tx_last64;

/* ------------------------------------------------------------------ PMA */
static void pma_write(uint16_t addr, const uint8_t *b, uint16_t n)
{
    volatile uint32_t *p = (volatile uint32_t *)(USB_PMA_BASE + 2u * addr);
    for (uint16_t i = 0; i < n; i += 2) {
        uint16_t w = b[i];
        if (i + 1 < n) w |= (uint16_t)(b[i + 1] << 8);
        *p++ = w;
    }
}

static void pma_read(uint16_t addr, uint8_t *b, uint16_t n)
{
    volatile uint32_t *p = (volatile uint32_t *)(USB_PMA_BASE + 2u * addr);
    for (uint16_t i = 0; i < n; i += 2) {
        uint16_t w = (uint16_t)*p++;
        b[i] = (uint8_t)w;
        if (i + 1 < n) b[i + 1] = (uint8_t)(w >> 8);
    }
}

/* ------------------------------------------------------------------ EPnR */
static void ep_set_tx(int ep, uint32_t stat)
{
    uint32_t r = USB_EPR(ep);
    USB_EPR(ep) = (((r & (EP_KEEP | EP_STAT_TX)) ^ (stat << 4)) | EP_CTR_RX | EP_CTR_TX);
}

static void ep_set_rx(int ep, uint32_t stat)
{
    uint32_t r = USB_EPR(ep);
    USB_EPR(ep) = (((r & (EP_KEEP | EP_STAT_RX)) ^ (stat << 12)) | EP_CTR_RX | EP_CTR_TX);
}

static void ep_clear_ctr_rx(int ep) { USB_EPR(ep) = (USB_EPR(ep) & EP_KEEP) | EP_CTR_TX; }
static void ep_clear_ctr_tx(int ep) { USB_EPR(ep) = (USB_EPR(ep) & EP_KEEP) | EP_CTR_RX; }

static void ep_init(int ep, uint32_t type, uint32_t rx, uint32_t tx)
{
    uint32_t r = USB_EPR(ep);
    uint32_t tog = (r & (EP_STAT_RX | EP_STAT_TX | EP_DTOG_RX | EP_DTOG_TX)) ^ ((rx << 12) | (tx << 4));
    USB_EPR(ep) = type | (uint32_t)ep | EP_CTR_RX | EP_CTR_TX | tog;
}

/* ------------------------------------------------------------------ EP0 */
static void ep0_send_chunk(void)
{
    uint16_t n = ep0_left > 64 ? 64 : ep0_left;
    pma_write(PMA_EP0_TX, ep0_ptr, n);
    BT(0, 2) = n;
    ep0_ptr += n;
    ep0_left -= n;
    if (n < 64) ep0_zlp = 0;
    ep_set_tx(0, S_VALID);
}

static void ep0_send(const uint8_t *d, uint16_t len, uint16_t wlength)
{
    if (len > wlength) len = wlength;
    ep0_ptr = d;
    ep0_left = len;
    ep0_zlp = (len < wlength) && (len % 64 == 0);
    ep0_send_chunk();
}

static void ep0_stall(void)
{
    ep_set_tx(0, S_STALL);
    ep_set_rx(0, S_STALL);
}

static const uint8_t *string_desc(uint8_t idx, uint16_t *len)
{
    const char *s;
    if (idx == 0) {
        static const uint8_t lang[4] = {4, 3, 0x09, 0x04};
        *len = 4;
        return lang;
    }
    if (idx == 1 || idx == 2) s = str_ascii[idx - 1];
    else if (idx == 3) s = serial_str;
    else return 0;
    size_t n = strlen(s);
    if (n > 32) n = 32;
    str_buf[0] = (uint8_t)(2 + 2 * n);
    str_buf[1] = 3;
    for (size_t i = 0; i < n; i++) { str_buf[2 + 2 * i] = (uint8_t)s[i]; str_buf[3 + 2 * i] = 0; }
    *len = str_buf[0];
    return str_buf;
}

static void on_setup(const uint8_t *s)
{
    uint8_t bm = s[0], req = s[1];
    uint16_t wval = (uint16_t)(s[2] | (s[3] << 8));
    uint16_t wlen = (uint16_t)(s[6] | (s[7] << 8));
    static const uint8_t zero2[2] = {0, 0};
    static uint8_t cfg_val[1];

    if ((bm & 0x60) == 0x00) {                     /* richieste standard */
        switch (req) {
        case 6: {                                  /* GET_DESCRIPTOR */
            uint8_t type = (uint8_t)(wval >> 8);
            uint16_t len;
            const uint8_t *d;
            if (type == 1) { ep0_send(dev_desc, sizeof dev_desc, wlen); return; }
            if (type == 2) { ep0_send(cfg_desc, sizeof cfg_desc, wlen); return; }
            if (type == 3 && (d = string_desc((uint8_t)wval, &len))) { ep0_send(d, len, wlen); return; }
            break;
        }
        case 5:                                    /* SET_ADDRESS: applicato dopo lo stato */
            pending_addr = (uint8_t)(wval & 0x7F);
            ep0_send(0, 0, 0);
            return;
        case 9:                                    /* SET_CONFIGURATION */
            configured = (uint8_t)wval;
            cfg_val[0] = configured;
            if (configured) {
                ep_init(1, T_BULK, S_VALID, S_NAK);
                ep_init(2, T_INTERRUPT, S_DISABLED, S_NAK);
                tx_busy = 0;
            }
            ep0_send(0, 0, 0);
            return;
        case 8:                                    /* GET_CONFIGURATION */
            cfg_val[0] = configured;
            ep0_send(cfg_val, 1, wlen);
            return;
        case 0:                                    /* GET_STATUS */
            ep0_send(zero2, 2, wlen);
            return;
        case 1: case 3: case 11:                   /* CLEAR/SET_FEATURE, SET_INTERFACE */
            ep0_send(0, 0, 0);
            return;
        default:
            break;
        }
    } else if ((bm & 0x60) == 0x20) {              /* richieste di classe CDC */
        switch (req) {
        case 0x20:                                 /* SET_LINE_CODING: segue fase dati OUT */
            expect_line_coding = 1;
            ep_set_rx(0, S_VALID);
            return;
        case 0x21:                                 /* GET_LINE_CODING */
            ep0_send(line_coding, 7, wlen);
            return;
        case 0x22:                                 /* SET_CONTROL_LINE_STATE */
            ep0_send(0, 0, 0);
            return;
        default:
            break;
        }
    }
    ep0_stall();
}

static void ep0_handle(void)
{
    uint32_t r = USB_EPR(0);
    if (r & EP_CTR_TX) {
        ep_clear_ctr_tx(0);
        if (pending_addr) {
            USB_DADDR = 0x80u | pending_addr;
            pending_addr = 0;
        }
        if (ep0_left || ep0_zlp) {
            if (!ep0_left) ep0_zlp = 0;
            ep0_send_chunk();
        }
    }
    if (r & EP_CTR_RX) {
        uint8_t buf[64];
        uint16_t n = (uint16_t)(BT(0, 6) & 0x3FF);
        if (n > 64) n = 64;
        pma_read(PMA_EP0_RX, buf, n);
        ep_clear_ctr_rx(0);
        if (r & EP_SETUP) {
            expect_line_coding = 0;
            on_setup(buf);
        } else if (expect_line_coding) {
            expect_line_coding = 0;
            memcpy(line_coding, buf, n < 7 ? n : 7);
            ep0_send(0, 0, 0);
        }
        ep_set_rx(0, S_VALID);
    }
}

/* ------------------------------------------------------------------ EP1 dati */
static void ep1_pump(void)
{
    if (!configured || tx_busy) return;
    uint8_t pkt[64];
    uint16_t n = 0;
    while (n < 64 && txt != txh) {
        pkt[n++] = (uint8_t)txq[txt];
        txt = (txt + 1) % TXQ;
    }
    if (!n && !tx_last64) return;                 /* niente da inviare (o ZLP gia' inviato) */
    pma_write(PMA_EP1_TX, pkt, n);
    BT(1, 2) = n;
    tx_last64 = (n == 64);
    tx_busy = 1;
    ep_set_tx(1, S_VALID);
}

static void ep1_handle(void)
{
    uint32_t r = USB_EPR(1);
    if (r & EP_CTR_TX) {
        ep_clear_ctr_tx(1);
        tx_busy = 0;
    }
    if (r & EP_CTR_RX) {
        uint8_t buf[64];
        uint16_t n = (uint16_t)(BT(1, 6) & 0x3FF);
        if (n > 64) n = 64;
        pma_read(PMA_EP1_RX, buf, n);
        ep_clear_ctr_rx(1);
        usb_rx_cb((const char *)buf, n);
        ep_set_rx(1, S_VALID);
    }
}

/* ------------------------------------------------------------------ API */
static void usb_reset(void)
{
    USB_BTABLE = 0;
    BT(0, 0) = PMA_EP0_TX; BT(0, 2) = 0; BT(0, 4) = PMA_EP0_RX; BT(0, 6) = 0x8400;   /* 64 byte */
    BT(1, 0) = PMA_EP1_TX; BT(1, 2) = 0; BT(1, 4) = PMA_EP1_RX; BT(1, 6) = 0x8400;
    BT(2, 0) = PMA_EP2_TX; BT(2, 2) = 0; BT(2, 4) = 0;          BT(2, 6) = 0;
    ep_init(0, T_CONTROL, S_VALID, S_NAK);
    USB_DADDR = 0x80u;
    configured = 0;
    pending_addr = 0;
    ep0_left = 0;
    ep0_zlp = 0;
    tx_busy = 0;
    tx_last64 = 0;
}

void usb_init(const uint32_t uid[3])
{
    static const char hx[] = "0123456789ABCDEF";
    int k = 0;
    for (int w = 2; w >= 0; w--)
        for (int i = 7; i >= 0; i--) serial_str[k++] = hx[(uid[w] >> (4 * i)) & 0xF];
    serial_str[k] = 0;
    USB_CNTR = 1u;                                 /* FRES, PDWN = 0 */
    for (volatile int i = 0; i < 200; i++) {}
    USB_CNTR = 0;
    USB_ISTR = 0;
    usb_reset();
}

void usb_connect(int on) { board_usb_pullup(on); }
int usb_configured(void) { return configured != 0; }

void usb_poll(void)
{
    uint32_t istr = USB_ISTR;
    if (istr & ISTR_RESET) {
        USB_ISTR = (uint16_t)~ISTR_RESET;
        usb_reset();
    }
    if (istr & 0x1F00u & ~ISTR_RESET)              /* SUSP, WKUP, ERR, PMAOVR, SOF/ESOF: ignorati */
        USB_ISTR = (uint16_t)~(istr & 0x7B00u);
    while ((istr = USB_ISTR) & ISTR_CTR) {
        int ep = (int)(istr & 0xF);
        if (ep == 0) ep0_handle();
        else if (ep == 1) ep1_handle();
        else { ep_clear_ctr_rx(ep); ep_clear_ctr_tx(ep); }
    }
    ep1_pump();
}

size_t usb_write(const char *s, size_t n)
{
    size_t i = 0;
    for (; i < n; i++) {
        uint32_t nh = (txh + 1) % TXQ;
        if (nh == txt) break;                      /* coda piena: i dati in eccesso sono scartati */
        txq[txh] = s[i];
        txh = nh;
    }
    return i;
}
