import time
import math
import board
import digitalio
import neopixel

# === LCD Setup ===
from adafruit_pcf8574 import PCF8574
from adafruit_character_lcd.character_lcd import Character_LCD_Mono
import busio

# === Config ===
TOUCH_PIN = board.D4     # TTP223 OUT → GPIO17
LED_PIN = board.D18       # NeoPixel DIN → GPIO18
NUM_PIXELS = 150
BRIGHTNESS = 0.3
WAVE_SPEED = 0.05

# === I2C LCD Setup ===
print("I2C LCD ...")
i2c = busio.I2C(board.SCL, board.SDA)
pcf = PCF8574(i2c, address=0x25)
time.sleep(0.5)

print("Backlight ...")
rs = pcf.get_pin(0)
en = pcf.get_pin(2)
d4 = pcf.get_pin(4)
d5 = pcf.get_pin(5)
d6 = pcf.get_pin(6)
d7 = pcf.get_pin(7)
backlight = pcf.get_pin(3)
backlight.switch_to_output(value=True)

lcd_columns = 16
lcd_rows = 2
lcd = Character_LCD_Mono(rs, en, d4, d5, d6, d7, columns=lcd_columns, lines=lcd_rows)

# === Touch input setup ===
print("Touch sensor ...")
touch = digitalio.DigitalInOut(TOUCH_PIN)
touch.direction = digitalio.Direction.INPUT
touch.pull = digitalio.Pull.DOWN  # TTP223 idles LOW, goes HIGH on touch

print("NeoPixel ...")
# === NeoPixel strip setup ===
pixels = neopixel.NeoPixel(LED_PIN, NUM_PIXELS, brightness=BRIGHTNESS, auto_write=False)

print("Initialized so far!")

# === Animation Loop ===
def wave_animation():
    t = time.monotonic()
    for i in range(NUM_PIXELS):
        brightness = (math.sin((i / 5.0) + t * 3) + 1) / 2  # Range 0–1
        r = int(255 * brightness)
        g = int(64 * brightness)
        b = int(255 * (1 - brightness))
        pixels[i] = (r, g, b)
    pixels.show()

print("Running. Touch the sensor to stop the animation.")

try:
    lcd.clear()
    lcd.message = "Follow lights to\npick up item"
    print("Follow lights to pick up item")

    last_touch_state = False

    while True:
        if touch.value:
            if not last_touch_state:
                lcd.clear()
                lcd.message = "Waiting for next\nactivation..."
                print("Waiting for next activation")
                last_touch_state = True

            pixels.fill((0, 0, 0))
            pixels.show()
            time.sleep(0.1)
        else:
            if last_touch_state:
                lcd.clear()
                lcd.message = "Follow lights to\npick up item"
                print("Follow lights to pick up item")
                last_touch_state = False

            wave_animation()
            time.sleep(WAVE_SPEED)

except KeyboardInterrupt:
    pixels.fill((0, 0, 0))
    pixels.show()
    lcd.clear()
    lcd.message = "Stopped by user"
    print("\nStopped.")

