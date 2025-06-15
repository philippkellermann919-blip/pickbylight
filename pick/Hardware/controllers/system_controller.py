import time
import os
import sys
from .display_controller import LCDDisplay
from .led_controller import LEDStrip
from .button_controller import TouchSensor
import board
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

# Add project root to sys.path so Django modules can be imported
sys.path.insert(0, BASE_DIR)
from pickcontrol.models import Box

class Microcontroller:
    def __init__(self):
        # Only active LCD
        self.lcds = {
            # Commented-out LCDs
            # 1 : LCDDisplay(i2c_address=0x20)
            # 2 : LCDDisplay(i2c_address=0x21)
            # 3 : LCDDisplay(i2c_address=0x22)
            # lcd4 : LCDDisplay(i2c_address=0x23)
            1 : LCDDisplay(i2c_address=0x24),
            2 : LCDDisplay(i2c_address=0x25),
            # lcd7 : LCDDisplay(i2c_address=0x26)
            # lcd8 : LCDDisplay(i2c_address=0x27)
        }

        self.led_strip = LEDStrip()

        self.touch_sensors = {
            1: TouchSensor(board.D4),  # Only D4 enabled
            2: TouchSensor(board.D17),
            # 3: TouchSensor(board.D27),
            # 4: TouchSensor(board.D22),
            # 5: TouchSensor(board.D10),
            # 6: TouchSensor(board.D5),
            # 7: TouchSensor(board.D0),
            # 8: TouchSensor(board.D6),
        }

        self.orderstatus = False

    def wait_for_box_touch(self, box_position):
        sensor = self.touch_sensors.get(box_position)
        if not sensor:
            print(f"[WARN] No button configured for Box {box_position}")
            return
        while not sensor.check_state():
            time.sleep(0.1)
    def writeTempMessage(self,lcd, abzug,pos):
        box = Box.objects.get(position=pos)
        try:
            lcd.display_message(f"{box.form} {box.color}\nStock: {box.stock}- {abzug}")
        except Box.DoesNotExist:
            print("konnte lcd nicht finde")
            
    def excecuteOrder(self, dbObj):
        time.sleep(2)
        self.lcd6.clear()
        self.led_strip.clear()
        return "taskfinished"

    def initial(self):
        for pos, lcd in self.lcds.items():
            try:
                box = Box.objects.get(position=pos)
                lcd.clear()
                lcd.display_message(f"{box.form} {box.color}\nStock: {box.stock}")
            except Box.DoesNotExist:
                lcd.display_message(f"Box {pos} not found")