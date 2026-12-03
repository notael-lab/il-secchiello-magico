#ifndef USB_CDC_H
#define USB_CDC_H
#include <stddef.h>
#include <stdint.h>

void usb_init(const uint32_t uid[3]);
void usb_poll(void);                         /* polling: nessun interrupt */
void usb_connect(int on);                    /* pull-up D+ */
int  usb_configured(void);
size_t usb_write(const char *s, size_t n);   /* ritorna i byte accodati */
/* callback verso l'applicazione */
void usb_rx_cb(const char *data, size_t n);

#endif
