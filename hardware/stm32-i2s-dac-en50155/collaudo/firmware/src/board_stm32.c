/* Implementazione su STM32F103RCT6 (schema HW-AUD-001). */
#include <string.h>
#include "board.h"
#include "regs.h"

/* ---- assegnazione pin (foglio 2 dello schema) */
#define PIN_LED_RUN    GPIOB_BASE, 0
#define PIN_LED_ERR    GPIOB_BASE, 1
#define PIN_LED_AUDIO  GPIOC_BASE, 4
#define PIN_LED_USB    GPIOC_BASE, 5
#define PIN_USB_PU     GPIOC_BASE, 8
#define PIN_VBUS_DET   GPIOC_BASE, 9
#define PIN_XSMT       GPIOC_BASE, 10

#define NV_ADDR   0x0803F800u
#define NV_MAGIC  0x4E564431u     /* "NVD1" */

static volatile uint32_t ms;
static uint32_t sysclk = 8000000;
static int hse_ok;
static uint32_t fs;
static uint32_t rst_flags;
static int muted;

void SysTick_Handler(void) { ms++; }

static void pin_cfg(uint32_t port, int pin, uint32_t mode)
{
    volatile uint32_t *cr = pin < 8 ? &GPIO_CRL(port) : &GPIO_CRH(port);
    int sh = (pin & 7) * 4;
    *cr = (*cr & ~(0xFu << sh)) | (mode << sh);
}

static void pin_set(uint32_t port, int pin, int on)
{
    GPIO_BSRR(port) = on ? (1u << pin) : (1u << (pin + 16));
}

static int pin_get(uint32_t port, int pin) { return (GPIO_IDR(port) >> pin) & 1; }

static void clock_init(void)
{
    RCC_CR |= RCC_CR_HSEON;
    for (uint32_t t = 0; t < 500000; t++)
        if (RCC_CR & RCC_CR_HSERDY) { hse_ok = 1; break; }
    FLASH_ACR = 0x10 | 2;                              /* prefetch, 2 wait state */
    if (hse_ok) {
        /* HSE 8 MHz x9 = 72 MHz; APB1 /2; ADC /6; USB = PLL/1.5 = 48 MHz */
        RCC_CFGR = (1u << 16) | (7u << 18) | (4u << 8) | (2u << 14);
        RCC_CR |= RCC_CR_CSSON;
        sysclk = 72000000;
    } else {
        /* ripiego: HSI/2 x12 = 48 MHz, USB = PLL/1 */
        RCC_CFGR = (10u << 18) | (4u << 8) | (2u << 14) | (1u << 22);
        sysclk = 48000000;
    }
    RCC_CR |= RCC_CR_PLLON;
    while (!(RCC_CR & RCC_CR_PLLRDY)) {}
    RCC_CFGR |= 2u;                                    /* SYSCLK = PLL */
    while (((RCC_CFGR >> 2) & 3u) != 2u) {}
}

static void adc_init(void)
{
    ADC1_CR2 = 1u;                                     /* ADON */
    for (volatile int i = 0; i < 1000; i++) {}
    ADC1_CR2 |= (1u << 3);                             /* RSTCAL */
    while (ADC1_CR2 & (1u << 3)) {}
    ADC1_CR2 |= (1u << 2);                             /* CAL */
    while (ADC1_CR2 & (1u << 2)) {}
    ADC1_SMPR2 = 7u;                                   /* ch0: 239,5 cicli */
    ADC1_SMPR1 = (7u << 18) | (7u << 21);              /* ch16, ch17 */
    ADC1_SQR1 = 0;
    ADC1_CR2 |= (1u << 23) | (1u << 20) | (7u << 17);  /* TSVREFE, EXTTRIG, SWSTART */
}

static uint32_t adc_read(int ch)
{
    uint32_t sum = 0;
    ADC1_SQR3 = (uint32_t)ch;
    for (int i = 0; i < 16; i++) {
        ADC1_CR2 |= (1u << 22);
        while (!(ADC1_SR & 2u)) {}
        sum += ADC1_DR & 0xFFFu;
    }
    return sum / 16;
}

void board_init(void)
{
    uint32_t csr = RCC_CSR;
    rst_flags = (csr >> 26) & 0x3Fu;
    RCC_CSR |= (1u << 24);                             /* RMVF */
    clock_init();
    SYST_RVR = sysclk / 1000 - 1;
    SYST_CVR = 0;
    SYST_CSR = 7;
    RCC_AHBENR |= 1u;                                  /* DMA1 */
    RCC_APB2ENR |= (1u << 0) | (1u << 2) | (1u << 3) | (1u << 4) | (1u << 9);   /* AFIO, GPIOA/B/C, ADC1 */
    RCC_APB1ENR |= (1u << 14) | (1u << 23);            /* SPI2, USB */

    pin_cfg(PIN_LED_RUN, 0x2);
    pin_cfg(PIN_LED_ERR, 0x2);
    pin_cfg(PIN_LED_AUDIO, 0x2);
    pin_cfg(PIN_LED_USB, 0x2);
    pin_cfg(PIN_USB_PU, 0x2);
    pin_set(PIN_USB_PU, 0);
    pin_cfg(PIN_VBUS_DET, 0x4);
    pin_cfg(PIN_XSMT, 0x2);
    pin_set(PIN_XSMT, 0);
    pin_cfg(GPIOA_BASE, 0, 0x0);                       /* PA0 analogico (VMON_5V) */
    pin_cfg(GPIOB_BASE, 12, 0xB);                      /* I2S2_WS */
    pin_cfg(GPIOB_BASE, 13, 0xB);                      /* I2S2_CK */
    pin_cfg(GPIOB_BASE, 15, 0xB);                      /* I2S2_SD */
    pin_cfg(GPIOC_BASE, 6, 0xB);                       /* I2S2_MCK */
    adc_init();

    /* I2S: Fs = SYSCLK / (256 * N) con MCLK abilitato */
    uint32_t n = (sysclk + 256u * 24000u) / (256u * 48000u);
    fs = sysclk / (256u * n);
    SPI2_I2SPR = (n / 2) | ((n & 1u) << 8) | (1u << 9);
}

uint32_t board_millis(void) { return ms; }

void board_led(int led, int on)
{
    switch (led) {
    case LED_RUN: pin_set(PIN_LED_RUN, on); break;
    case LED_ERR: pin_set(PIN_LED_ERR, on); break;
    case LED_AUDIO: pin_set(PIN_LED_AUDIO, on); break;
    case LED_USB: pin_set(PIN_LED_USB, on); break;
    default: break;
    }
}

void board_mute(int m) { muted = m; pin_set(PIN_XSMT, !m); }
int board_get_mute(void) { return muted; }
uint32_t board_fs_hz(void) { return fs; }

void board_audio_stop(void)
{
    SPI2_I2SCFGR &= ~(1u << 10);
    DMA1_CCR5 = 0;
    SPI2_CR2 = 0;
}

void board_audio_start(const int16_t *buf, uint32_t frames)
{
    DMA1_CPAR5 = SPI2_DR_ADDR;
    DMA1_CMAR5 = (uint32_t)buf;
    DMA1_CNDTR5 = 2u * frames;
    /* memoria -> periferica, incremento memoria, circolare, 16/16 bit, priorita' alta, EN */
    DMA1_CCR5 = (1u << 4) | (1u << 7) | (1u << 5) | (1u << 8) | (1u << 10) | (2u << 12) | 1u;
    SPI2_CR2 = (1u << 1);                              /* TXDMAEN */
    /* I2S master TX, Philips, 16 bit in canale da 16 bit */
    SPI2_I2SCFGR = (1u << 11) | (2u << 8);
    SPI2_I2SCFGR |= (1u << 10);                        /* I2SE */
}

int board_vbus(void) { return pin_get(PIN_VBUS_DET); }

int board_vdda_mv(void)
{
    uint32_t r = adc_read(17);                         /* VREFINT 1,20 V tipici */
    return r ? (int)(1200u * 4095u / r) : 0;
}

int board_v5_mv(void)
{
    /* partitore R4/R5 10k/10k */
    return (int)((uint32_t)board_vdda_mv() * adc_read(0) * 2u / 4095u);
}

int board_temp_dc(void)
{
    int mv = (int)((uint32_t)board_vdda_mv() * adc_read(16) / 4095u);
    return (1430 - mv) * 100 / 43 + 250;               /* V25 = 1,43 V, 4,3 mV/C */
}

void board_uid(uint32_t uid[3])
{
    for (int i = 0; i < 3; i++) uid[i] = REG32(UID_BASE + 4u * i);
}

uint32_t board_sysclk_hz(void) { return sysclk; }
int board_hse_ok(void) { return hse_ok; }
uint32_t board_reset_flags(void)
{
    /* CSR: 26 PIN, 27 POR, 28 SFT, 29 IWDG, 30 WWDG, 31 LPWR */
    return rst_flags;
}

int board_ram_test(void)
{
    /* prova distruttiva su un blocco libero in cima alla RAM (sotto lo stack) */
    extern uint32_t _ebss;
    volatile uint32_t *p = (volatile uint32_t *)(((uint32_t)&_ebss + 1024u) & ~3u);
    const uint32_t words = 2048;
    for (uint32_t i = 0; i < words; i++) p[i] = 0xA5A5A5A5u ^ i;
    for (uint32_t i = 0; i < words; i++) if (p[i] != (0xA5A5A5A5u ^ i)) return -1;
    for (uint32_t i = 0; i < words; i++) p[i] = ~(0xA5A5A5A5u ^ i);
    for (uint32_t i = 0; i < words; i++) if (p[i] != ~(0xA5A5A5A5u ^ i)) return -1;
    return 0;
}

uint32_t board_flash_kb(void) { return FLASH_SIZE_KB; }

static int flash_wait(void)
{
    while (FLASH_SR & FLASH_SR_BSY) {}
    uint32_t sr = FLASH_SR;
    FLASH_SR = FLASH_SR_EOP | FLASH_SR_PGERR | FLASH_SR_WRPRTERR;
    return (sr & (FLASH_SR_PGERR | FLASH_SR_WRPRTERR)) ? -1 : 0;
}

int board_nv_write(const char *s)
{
    uint16_t buf[36];
    size_t n = strlen(s);
    if (n > 63) return -1;
    memset(buf, 0xFF, sizeof buf);
    buf[0] = (uint16_t)(NV_MAGIC & 0xFFFF);
    buf[1] = (uint16_t)(NV_MAGIC >> 16);
    buf[2] = (uint16_t)n;
    memcpy(&buf[3], s, n);
    int err = 0;
    FLASH_KEYR = 0x45670123u;
    FLASH_KEYR = 0xCDEF89ABu;
    FLASH_CR = FLASH_CR_PER;
    FLASH_AR = NV_ADDR;
    FLASH_CR |= FLASH_CR_STRT;
    err |= flash_wait();
    FLASH_CR = FLASH_CR_PG;
    for (unsigned i = 0; i < 3 + (n + 1) / 2; i++) {
        *(volatile uint16_t *)(NV_ADDR + 2u * i) = buf[i];
        err |= flash_wait();
    }
    FLASH_CR = FLASH_CR_LOCK;
    return err;
}

int board_nv_read(char *s, int max)
{
    const volatile uint16_t *p = (const volatile uint16_t *)NV_ADDR;
    if ((p[0] | ((uint32_t)p[1] << 16)) != NV_MAGIC) return -1;
    int n = p[2];
    if (n > max - 1) n = max - 1;
    memcpy(s, (const void *)(NV_ADDR + 6u), (size_t)n);
    s[n] = 0;
    return n;
}

void board_reset(void)
{
    SCB_AIRCR = 0x05FA0004u;
    for (;;) {}
}

void board_watchdog_test(void)
{
    IWDG_KR = 0x5555;
    IWDG_PR = 0;           /* LSI ~40 kHz / 4 */
    IWDG_RLR = 1000;       /* ~100 ms */
    IWDG_KR = 0xCCCC;
    for (;;) {}            /* nessun refresh: deve intervenire il watchdog */
}

/* ---- USB: pull-up D+ comandato da PC8 solo con VBUS presente (dispositivo self-powered) */
void board_usb_pullup(int on) { pin_set(PIN_USB_PU, on); }
