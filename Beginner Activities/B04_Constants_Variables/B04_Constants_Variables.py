# ================================================================================
# Beginner Activity 4: Constants and Variables [Activity_B04_Constants_Variables.py]
# Version: 0.1
# Updated: November 16, 2026
#
# Platform: Cytron Maker Pi RP2040
# Requires: Maker_Pi.py board module file
# ================================================================================

# IMPORTANT: Copy Maker_Pi.py onto your Maker Pi board.
import Maker_Pi as makerpi  # Set up Maker Pi

import time

# --- Program Constants ----------------
BLINK_DELAY = const(200)

# --- Program Variables ----------------
switch_gp21_pressed = False
display_pattern = False

makerpi.neopixel_set_color(makerpi.GREEN, 0)  # Use NeoPixel LED 0 as a status indicator

while True:
    SW2_pressed = (makerpi.SWITCH_GP21.value() == 0)

    # Start pattern with SW2 press
    if SW2_pressed:
        display_pattern = True

    # Show pattern on LEDs
    if display_pattern:
        makerpi.LED_GP2.on()
        time.sleep_ms(BLINK_DELAY)
        makerpi.LED_GP3.on()
        time.sleep_ms(BLINK_DELAY)
        makerpi.LED_GP4.on()
        time.sleep_ms(BLINK_DELAY)
        makerpi.LED_GP5.on()
        time.sleep_ms(BLINK_DELAY)
        makerpi.LED_GP2.off()
        time.sleep_ms(BLINK_DELAY)
        makerpi.LED_GP3.off()
        time.sleep_ms(BLINK_DELAY)
        makerpi.LED_GP4.off()
        time.sleep_ms(BLINK_DELAY)
        makerpi.LED_GP5.off()
        time.sleep_ms(BLINK_DELAY)
        display_pattern = False

    time.sleep_ms(20)  # Short delay for button debouncing
