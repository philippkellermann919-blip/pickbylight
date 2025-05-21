import time
from pickcontrol.models import Box
from .display_controller import LCDDisplay
from .led_controller import LEDStrip
from .button_controller import TouchSensor
import board

class Microcontroller:
    def __init__(self):
        # Two displays
        self.lcd1 = LCDDisplay(i2c_address=0x26)  # For Box 1
        self.lcd2 = LCDDisplay(i2c_address=0x27)  # For Box 2

        # Shared LED strip
        self.led_strip = LEDStrip()

        # Scalable button setup: 2 for now, up to 9 later
        self.touch_sensors = {
            1: TouchSensor(board.D4),  # GPIO4 for Box 1
            2: TouchSensor(board.D5),  # GPIO5 for Box 2
            # Extend later: 3–9 → board.D6 to board.D12
        }

        self.orderstatus = False

    def wait_for_box_touch(self, box_position):
        """Waits for a touch sensor tied to a specific box position."""
        sensor = self.touch_sensors.get(box_position)
        if not sensor:
            print(f"[WARN] No button configured for Box {box_position}")
            return
        while not sensor.check_state():
            time.sleep(0.1)

    def excecuteOrder(self, dbObj):
        self.lcd1.display_message("Verarbeite\nAuftrag")
        time.sleep(2)
        self.lcd1.clear()
        self.lcd2.clear()
        self.led_strip.clear()
        return "taskfinished"

    def initial(self):
        # Show info for Box 1
        try:
            box1 = Box.objects.get(position=1)
            self.lcd1.display_message(f"{box1.form} {box1.color}\nStock: {box1.stock}")
        except Box.DoesNotExist:
            self.lcd1.display_message("Box 1 not found")

        # Show info for Box 2
        try:
            box2 = Box.objects.get(position=2)
            self.lcd2.display_message(f"{box2.form} {box2.color}\nStock: {box2.stock}")
        except Box.DoesNotExist:
            self.lcd2.display_message("Box 2 not found")

# Debug/Test entry point
if __name__ == "__main__":
    controller = Microcontroller()
    controller.initial()
