/* Firmware di collaudo HW-AUD: porta seriale virtuale USB con interprete di comandi. */
#include "app.h"
#include "board.h"
#include "usb_cdc.h"

void usb_rx_cb(const char *data, size_t n) { app_rx(data, n); }

void app_out(const char *s, size_t n)
{
    /* attende spazio in coda per al massimo 20 ms, poi scarta */
    uint32_t t0 = board_millis();
    size_t done = 0;
    while (done < n) {
        done += usb_write(s + done, n - done);
        if (done < n) {
            usb_poll();
            if (board_millis() - t0 > 20) break;
        }
    }
}

int board_usb_configured(void) { return usb_configured(); }

int main(void)
{
    uint32_t uid[3];
    board_init();
    board_uid(uid);
    usb_init(uid);
    app_init();
    int connected = 0;
    for (;;) {
        int vbus = board_vbus();
        if (vbus != connected) {                   /* soft-connect solo con il PC collegato */
            connected = vbus;
            usb_connect(vbus);
        }
        usb_poll();
        app_poll();
    }
}
