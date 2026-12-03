/* Simulatore: stdin/stdout al posto della porta USB CDC. */
#include <stdio.h>
#include <string.h>
#include "app.h"
#include "board.h"

void app_out(const char *s, size_t n) { fwrite(s, 1, n, stdout); fflush(stdout); }

int main(void)
{
    char buf[256];
    board_init();
    app_init();
    while (fgets(buf, sizeof buf, stdin)) {
        app_poll();                 /* eventi scaduti (reset, watchdog) prima del nuovo comando */
        app_rx(buf, strlen(buf));
        app_poll();
    }
    return 0;
}
