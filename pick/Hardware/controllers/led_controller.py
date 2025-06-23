import board
import neopixel

class LEDStrip:
    def __init__(self, num_pixels=150, brightness=0.3, pin=board.D18):
        self.num_pixels = num_pixels
        self.pixels = neopixel.NeoPixel(pin, num_pixels, brightness=brightness, auto_write=False)

    def clear(self):
        self.pixels.fill((0, 0, 0))
        self.pixels.show()

    def set_pixel(self, start, end=None, color=(255, 0, 0)):
        """
        Light up a single pixel or a range.
        - If only start is provided: lights one pixel.
        - If start and end are provided: lights from start to end (inclusive).
        """
        if end is None:
            if 0 <= start < self.num_pixels:
                self.pixels[start] = color
        else:
            for i in range(start, min(end + 1, self.num_pixels)):
                self.pixels[i] = color
        self.pixels.show()

    def fill(self, color):
        self.pixels.fill(color)
        self.pixels.show()
