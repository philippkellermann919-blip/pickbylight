import time
import math
import board
import digitalio
import neopixel
from LCD import LCDDisplay

class Microcontroller:
    def __init__(self):
        #ADD LCD'S HERE
        self.lcd1 = LCDDisplay(i2c_address=0x27)
        #ADD LED Config
        self.pixels = neopixel.NeoPixel(board.D18, 150,brightness=0.3, auto_write=False)
        #ADD Buttons
        #Defined Order
        orderstatus= False

    def excecuteTask(self,lcd,index,pixels):
        try:
            while True:
                lcd.display_message("Follow lights to\npick up item")
                pixels[index] = (100, 0, 0)
                pixels.show()
        #currently exists for debbuging later probaply removed might also be useful dunno
        except KeyboardInterrupt:
            lcd.clear()
            pixels.fill((0, 0, 0))
            pixels.show()
            print("\nStopped.")
            return "taskfinished"
    #Debugging Test Programm
        
if __name__ == "__main__":
    controller = Microcontroller()
    result = controller.excecuteTask(controller.lcd1,80,controller.pixels)
    print(result)
