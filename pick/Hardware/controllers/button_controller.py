import digitalio
import board

class TouchSensor:
    def __init__(self, pin):
        self.touch = digitalio.DigitalInOut(pin)
        self.touch.direction = digitalio.Direction.INPUT
        self.touch.pull = digitalio.Pull.DOWN  # TTP223 idles LOW, goes HIGH on touch
        self.last_state = False

    def is_touched(self):
        """Returns the current state: True if touched, False otherwise."""
        return self.touch.value

    def check_state(self):
        """
        Returns True only on a new touch event (rising edge).
        Keeps track of previous state.
        """
        current = self.touch.value
        if current and not self.last_state:
            self.last_state = True
            return True
        elif not current:
            self.last_state = False
        return False