# Firmware di collaudo HW-AUD (STM32F103RCT6)
#   make        -> build/hwaud_testfw.elf / .hex / .bin  (arm-none-eabi-gcc)
#   make sim    -> build/hwaud_fwsim (interprete comandi sul PC, per il software di collaudo in simulazione)
#   make flash  -> programmazione con OpenOCD + ST-LINK
CC      = arm-none-eabi-gcc
OBJCOPY = arm-none-eabi-objcopy
SIZE    = arm-none-eabi-size
CFLAGS  = -mcpu=cortex-m3 -mthumb -Os -g -Wall -Wextra -Werror -std=c11 -ffunction-sections -fdata-sections \
          -ffreestanding -fno-builtin-printf
LDFLAGS = -T stm32f103rc.ld -nostartfiles -Wl,--gc-sections -Wl,-Map=build/hwaud_testfw.map -specs=nano.specs -lgcc
SRC     = src/startup.c src/main.c src/board_stm32.c src/usb_cdc.c src/app.c src/tone.c
SIM_SRC = src/sim_main.c src/board_sim.c src/app.c src/tone.c

all: build/hwaud_testfw.elf

build/hwaud_testfw.elf: $(SRC) src/*.h stm32f103rc.ld
	@mkdir -p build
	$(CC) $(CFLAGS) $(SRC) $(LDFLAGS) -o $@
	$(OBJCOPY) -O ihex $@ build/hwaud_testfw.hex
	$(OBJCOPY) -O binary $@ build/hwaud_testfw.bin
	$(SIZE) $@

sim: build/hwaud_fwsim

build/hwaud_fwsim: $(SIM_SRC) src/*.h
	@mkdir -p build
	gcc -O2 -Wall -Wextra -Werror -std=c11 -D_DEFAULT_SOURCE $(SIM_SRC) -o $@

flash: build/hwaud_testfw.elf
	openocd -f interface/stlink.cfg -f target/stm32f1x.cfg -c "program build/hwaud_testfw.elf verify reset exit"

clean:
	rm -rf build

.PHONY: all sim flash clean

test: sim
	gcc -O2 -Wall -Wextra -Werror -std=c11 test/tone_dump.c src/tone.c -o build/tone_dump
	python3 test/check_tone.py
	printf 'ID?\nTONE 1000 1500 -6\nTONE?\nSELFTEST\n' | build/hwaud_fwsim

.PHONY: test
