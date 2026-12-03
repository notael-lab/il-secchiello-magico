#ifndef APP_H
#define APP_H
#include <stddef.h>

#define FW_NAME    "HW-AUD-TESTFW"
#define FW_VERSION "1.0"

void app_init(void);
void app_rx(const char *data, size_t n);      /* byte ricevuti dal PC */
void app_poll(void);                          /* da chiamare nel ciclo principale */
/* uscita verso il PC: implementata da main (USB CDC o stdout) */
void app_out(const char *s, size_t n);

#endif
