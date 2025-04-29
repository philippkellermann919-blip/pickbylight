# lcd_display.py
from adafruit_character_lcd.character_lcd import Character_LCD_Mono
from adafruit_pcf8574 import PCF8574
import busio
import board
import time

class LCDDisplay:
    def __init__(self, i2c_address):
        # Setup I2C bus
        self.i2c = busio.I2C(board.SCL, board.SDA)
        # Setup PCF8574 chip at specific address
        self.pcf = PCF8574(self.i2c, address=i2c_address)
        
        time.sleep(0.5)  # Give some time for the PCF chip
        
        # Get virtual 'pins' from PCF
        self.rs = self.pcf.get_pin(0)
        self.en = self.pcf.get_pin(2)
        self.d4 = self.pcf.get_pin(4)
        self.d5 = self.pcf.get_pin(5)
        self.d6 = self.pcf.get_pin(6)
        self.d7 = self.pcf.get_pin(7)
        self.backlight = self.pcf.get_pin(3)
        
        self.backlight.switch_to_output(value=True)
        
        # Initialize the LCD
        self.lcd = Character_LCD_Mono(
            self.rs, self.en, self.d4, self.d5, self.d6, self.d7,
            columns=16, lines=2
        )
    def clear(self):
        self.lcd.clear()
        

    def display_message(self, message):
        self.lcd.message = message
