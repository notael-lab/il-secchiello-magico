/* Generatore di toni senza libm: sinusoide in virgola mobile (soft-float) calcolata una volta. */
#include "tone.h"

static double dsin(double x)
{
    const double PI = 3.14159265358979323846;
    while (x > PI) x -= 2.0 * PI;
    while (x < -PI) x += 2.0 * PI;
    /* riduzione a [-pi/2, pi/2] */
    if (x > PI / 2) x = PI - x;
    else if (x < -PI / 2) x = -PI - x;
    double x2 = x * x, term = x, sum = x;
    for (int n = 1; n < 10; n++) {
        term *= -x2 / ((2.0 * n) * (2.0 * n + 1.0));
        sum += term;
    }
    return sum;
}

static double db_to_gain(int db)
{
    double g = 1.0;
    for (int i = 0; i < -db; i++) g *= 0.89125093813374552;   /* 10^(-1/20) */
    return g;
}

int tone_fill(int16_t *buf, uint32_t fs_hz, uint32_t fl, uint32_t fr, int level_db)
{
    const double PI = 3.14159265358979323846;
    if (level_db > 0 || level_db < -100 || fs_hz == 0) return -1;
    uint32_t f[2] = {fl, fr};
    uint32_t cyc[2];
    for (int ch = 0; ch < 2; ch++) {
        if (f[ch] > TONE_FMAX_HZ) return -1;
        /* cicli interi nel buffer: f = cyc * fs / TONE_FRAMES */
        uint64_t num = (uint64_t)f[ch] * TONE_FRAMES;
        if (num % fs_hz) return -1;
        cyc[ch] = (uint32_t)(num / fs_hz);
        if (2u * cyc[ch] >= TONE_FRAMES) return -1;              /* oltre Nyquist */
    }
    double amp = 32767.0 * db_to_gain(level_db);
    for (uint32_t n = 0; n < TONE_FRAMES; n++) {
        for (int ch = 0; ch < 2; ch++) {
            double v = cyc[ch] ? amp * dsin(2.0 * PI * (double)(cyc[ch] * n % TONE_FRAMES) / TONE_FRAMES) : 0.0;
            long q = (long)(v >= 0 ? v + 0.5 : v - 0.5);
            if (q > 32767) q = 32767;
            if (q < -32768) q = -32768;
            buf[2 * n + ch] = (int16_t)q;
        }
    }
    return 0;
}
