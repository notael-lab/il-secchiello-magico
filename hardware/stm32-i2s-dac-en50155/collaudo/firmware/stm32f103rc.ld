/* STM32F103RC: 256 KB flash (l'ultima pagina da 2 KB e' riservata ai dati di collaudo), 48 KB RAM */
MEMORY
{
  FLASH (rx)  : ORIGIN = 0x08000000, LENGTH = 254K
  NVDATA (r)  : ORIGIN = 0x0803F800, LENGTH = 2K
  RAM (rwx)   : ORIGIN = 0x20000000, LENGTH = 48K
}
_estack = ORIGIN(RAM) + LENGTH(RAM);
_nvdata = ORIGIN(NVDATA);

SECTIONS
{
  .isr_vector : { KEEP(*(.isr_vector)) } > FLASH
  .text : { *(.text*) *(.rodata*) *(.ARM.exidx*) *(.ARM.extab*) . = ALIGN(4); _etext = .; } > FLASH
  .data : AT(_etext) { _sdata = .; *(.data*) . = ALIGN(4); _edata = .; } > RAM
  .bss : { _sbss = .; *(.bss*) *(COMMON) . = ALIGN(4); _ebss = .; } > RAM
  _ram_free = _ebss;
}
