/* Stampa il buffer generato da tone_fill (verifica della qualita' del tono, make test). */
#include <stdio.h>
#include <stdlib.h>
#include "../src/tone.h"

int main(int argc, char **argv)
{
    static int16_t buf[2 * TONE_FRAMES];
    if (argc < 4) return 2;
    if (tone_fill(buf, 46875, (uint32_t)atoi(argv[1]), (uint32_t)atoi(argv[2]), atoi(argv[3]))) return 1;
    for (unsigned i = 0; i < TONE_FRAMES; i++) printf("%d %d\n", buf[2 * i], buf[2 * i + 1]);
    return 0;
}
