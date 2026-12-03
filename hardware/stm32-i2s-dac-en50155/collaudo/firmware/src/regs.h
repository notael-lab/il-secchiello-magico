/* Registri STM32F103 (RM0008) usati dal firmware di collaudo. Nessuna dipendenza esterna. */
#ifndef REGS_H
#define REGS_H
#include <stdint.h>

#define REG32(a) (*(volatile uint32_t *)(a))

/* ---- RCC */
#define RCC_BASE      0x40021000u
#define RCC_CR        REG32(RCC_BASE + 0x00)
#define RCC_CFGR      REG32(RCC_BASE + 0x04)
#define RCC_AHBENR    REG32(RCC_BASE + 0x14)
#define RCC_APB2ENR   REG32(RCC_BASE + 0x18)
#define RCC_APB1ENR   REG32(RCC_BASE + 0x1C)
#define RCC_CSR       REG32(RCC_BASE + 0x24)
#define RCC_CR_HSION    (1u << 0)
#define RCC_CR_HSIRDY   (1u << 1)
#define RCC_CR_HSEON    (1u << 16)
#define RCC_CR_HSERDY   (1u << 17)
#define RCC_CR_CSSON    (1u << 19)
#define RCC_CR_PLLON    (1u << 24)
#define RCC_CR_PLLRDY   (1u << 25)

/* ---- FLASH */
#define FLASH_BASE_R  0x40022000u
#define FLASH_ACR     REG32(FLASH_BASE_R + 0x00)
#define FLASH_KEYR    REG32(FLASH_BASE_R + 0x04)
#define FLASH_SR      REG32(FLASH_BASE_R + 0x0C)
#define FLASH_CR      REG32(FLASH_BASE_R + 0x10)
#define FLASH_AR      REG32(FLASH_BASE_R + 0x14)
#define FLASH_SR_BSY      (1u << 0)
#define FLASH_SR_PGERR    (1u << 2)
#define FLASH_SR_WRPRTERR (1u << 4)
#define FLASH_SR_EOP      (1u << 5)
#define FLASH_CR_PG       (1u << 0)
#define FLASH_CR_PER      (1u << 1)
#define FLASH_CR_STRT     (1u << 6)
#define FLASH_CR_LOCK     (1u << 7)

/* ---- GPIO */
#define GPIOA_BASE    0x40010800u
#define GPIOB_BASE    0x40010C00u
#define GPIOC_BASE    0x40011000u
#define GPIO_CRL(b)   REG32((b) + 0x00)
#define GPIO_CRH(b)   REG32((b) + 0x04)
#define GPIO_IDR(b)   REG32((b) + 0x08)
#define GPIO_BSRR(b)  REG32((b) + 0x10)

/* ---- SPI2 / I2S2 */
#define SPI2_BASE     0x40003800u
#define SPI2_CR2      REG32(SPI2_BASE + 0x04)
#define SPI2_DR_ADDR  (SPI2_BASE + 0x0C)
#define SPI2_I2SCFGR  REG32(SPI2_BASE + 0x1C)
#define SPI2_I2SPR    REG32(SPI2_BASE + 0x20)

/* ---- DMA1 canale 5 (SPI2_TX) */
#define DMA1_BASE     0x40020000u
#define DMA1_CCR5     REG32(DMA1_BASE + 0x08 + 20u * 4)
#define DMA1_CNDTR5   REG32(DMA1_BASE + 0x0C + 20u * 4)
#define DMA1_CPAR5    REG32(DMA1_BASE + 0x10 + 20u * 4)
#define DMA1_CMAR5    REG32(DMA1_BASE + 0x14 + 20u * 4)

/* ---- ADC1 */
#define ADC1_BASE     0x40012400u
#define ADC1_SR       REG32(ADC1_BASE + 0x00)
#define ADC1_CR2      REG32(ADC1_BASE + 0x08)
#define ADC1_SMPR1    REG32(ADC1_BASE + 0x0C)
#define ADC1_SMPR2    REG32(ADC1_BASE + 0x10)
#define ADC1_SQR1     REG32(ADC1_BASE + 0x2C)
#define ADC1_SQR3     REG32(ADC1_BASE + 0x34)
#define ADC1_DR       REG32(ADC1_BASE + 0x4C)

/* ---- IWDG */
#define IWDG_KR       REG32(0x40003000u)
#define IWDG_PR       REG32(0x40003004u)
#define IWDG_RLR      REG32(0x40003008u)

/* ---- USB FS device */
#define USB_BASE      0x40005C00u
#define USB_EPR(n)    REG32(USB_BASE + 4u * (n))
#define USB_CNTR      REG32(USB_BASE + 0x40)
#define USB_ISTR      REG32(USB_BASE + 0x44)
#define USB_DADDR     REG32(USB_BASE + 0x4C)
#define USB_BTABLE    REG32(USB_BASE + 0x50)
#define USB_PMA_BASE  0x40006000u

/* ---- core */
#define SYST_CSR      REG32(0xE000E010u)
#define SYST_RVR      REG32(0xE000E014u)
#define SYST_CVR      REG32(0xE000E018u)
#define SCB_AIRCR     REG32(0xE000ED0Cu)
#define UID_BASE      0x1FFFF7E8u
#define FLASH_SIZE_KB (*(volatile uint16_t *)0x1FFFF7E0u)

#endif
