import time
from pickcontrol.models import Box
from .display_controller import LCDDisplay
from .led_controller import LEDStrip
from .button_controller import TouchSensor
import board

class Microcontroller:
    def __init__(self):

        # Initialize LCD display
        self.lcd1 = LCDDisplay(i2c_address=0x27)
        
        # Initialize LED strip (using default pin D18)
        self.led_strip = LEDStrip()

        # Initialize touch sensor (example pin D4 — adjust as needed)
        self.touch_sensor = TouchSensor(board.D4)

        # Placeholder for future order status logic
        self.orderstatus = False

        
    def excecuteOrder(self, dbObj):
        self.lcd1.display_message("Verarbeite\nAuftrag")
        time.sleep(2)
        self.lcd1.clear()
        self.led_strip.clear()
        return "taskfinished"

    
    def initial(self):
        try:
            box = Box.objects.get(position=1)
            self.lcd1.display_message(f"{box.form} {box.color}\nStock: {box.stock}")
        except Box.DoesNotExist:
            self.lcd1.display_message("Box 1 not found")

# Debug/Test entry point
if __name__ == "__main__":
    controller = Microcontroller()
    result = controller.excecuteTask(controller.lcd1, 10, 30, controller.led_strip)
    print(result)