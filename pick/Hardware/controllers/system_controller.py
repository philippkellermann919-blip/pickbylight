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
            1 : LCDDisplay(i2c_address=0x21),
            2 : LCDDisplay(i2c_address=0x22),
            3 : LCDDisplay(i2c_address=0x24),
            4 : LCDDisplay(i2c_address=0x27),
            5 : LCDDisplay(i2c_address=0x26),
            6:  LCDDisplay(i2c_address=0x23),
            7 : LCDDisplay(i2c_address=0x25),
            8 : LCDDisplay(i2c_address=0x20)
        }

        self.led_strip = LEDStrip()

        self.touch_sensors = {
            1: TouchSensor(board.D4),  # Only D4 enabled
            2: TouchSensor(board.D17),
            3: TouchSensor(board.D27),
            4: TouchSensor(board.D22),
            5: TouchSensor(board.D10),
            7: TouchSensor(board.D9),
            6: TouchSensor(board.D0),
            8: TouchSensor(board.D5),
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
    
    def clear_led_for_box(self, position):
        row = (position - 1) // 4
        pos_in_row = (position - 1) % 4
        row_offset = row * (4 * 8 + 16)
        start_led = row_offset + (pos_in_row * 8)
        self.led_strip.set_pixel(start_led, start_led + 7, (0, 0, 0))
    
    def ledSet(self, boxes, color=(0, 255, 0)):
        """
        Light up each box using the shelf-row logic.
        - 4 boxes per row
        - Each box takes 8 LEDs
        - Each row starts 16 LEDs after the previous one
        """

        for box in boxes:
            pos = box['position']  # Box position (1-based index)

            # Calculate row and position in row
            row = (pos - 1) // 4
            pos_in_row = (pos - 1) % 4

            # Compute LED start index
            row_offset = row * (4 * 8 + 16)  # 4 boxes + 16 jump
            start_led = row_offset + (pos_in_row * 8)
            end_led = start_led + 7  # 8 LEDs per box

            self.led_strip.set_pixel(start_led, end_led, color)

    def clear_led_for_boxes(self, boxes):
        for box in boxes:
            position = box["position"]
            self.clear_led_for_box(position)
        
        

    def initial(self):
        for pos, lcd in self.lcds.items():
            try:
                box = Box.objects.get(position=pos)
                lcd.clear()
                lcd.display_message(f"{box.form} {box.color}\nStock: {box.stock}")
            except Box.DoesNotExist:
                lcd.display_message(f"Box {pos} not found")
