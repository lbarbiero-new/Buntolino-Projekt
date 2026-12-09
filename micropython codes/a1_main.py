
# !!!!! THIS IS THE MAIN FILE THAT SHOULD ONLY BE RUN ON COM9 !!!!!


#imports
from machine import Pin
from time import sleep_ms
import random
from machine import I2C
from lcd_i2c import LCD
from espnow_manager import ESPNowManager
import json 
import neopixel

# Screen and dual button setup
bus = I2C(1,sda=Pin("D9"), scl=Pin("D8"))
button_start = Pin("A2", Pin.IN, Pin.PULL_UP)
button_stop = Pin("A3", Pin.IN, Pin.PULL_UP)


# puts 5V on Arduino pin
level_shift = Pin("D4", Pin.OUT)
level_shift.value(1)
p = Pin("D5", Pin.OUT)
n = neopixel.NeoPixel(p, 35) # 35 LEDs in total (5 rings of 7 LEDs each)

# Fill all LEDs of a specific ring with a given color
def fill_ring(color, ring_index):
    index = ring_index * 7
    for i in range(index, index + 7):
        n[i] = color
    n.write() # Make changes visible

fill_ring((5, 0, 0), 0) # Fill all LED with red
fill_ring((0, 5, 0), 1) # Fill all LED with green
fill_ring((0, 0, 5), 2) # Fill all LED with blue
fill_ring((5, 5, 0), 3) # Fill all LED with yellow
fill_ring((5, 1, 0), 4) # Fill all LED with orange

colors = ["red", "green", "blue", "yellow", "orange"]
light_colors = {
    "red": {
        "on": (100, 0, 0), 
        "off": (5, 0, 0)
        }, 
    "green": {
        "on": (0, 100, 0), 
        "off": (0, 5, 0)
        },
    "blue": {
        "on": (0, 0, 100), 
        "off": (0, 0, 5)
        }, 
    "yellow": {
        "on": (100, 100, 0), 
        "off": (5, 5, 0)
        }, 
    "orange": {
        "on": (100, 20, 0), 
        "off": (5, 1, 0)
        }
    }


# Adress of the second arduino (button arduino) for ESP-NOW communication (MAC address of the Arduino)
PEER = "3c 84 27 c3 30 84"

esp_manager = ESPNowManager()
my_mac = esp_manager.start()
print(f"My MAC address: {my_mac}")


# Generate a random sequence of colors of a given length
def generate_sequence(length):
        screen.show_click_message()
        sleep_ms(800)
        return [random.choice(colors) for _ in range(length)]
# game levels
level = 1
max_level = 4


# Screen patterns
ADDR = 0x27

CHAR_SMILE = [
    0b00000,
    0b01010,
    0b01010,
    0b00000,
    0b10001,
    0b01110,
    0b00000,
    0b00000,
]

CHAR_SAD = [
    0b00000,
    0b01010,
    0b01010,
    0b00000,
    0b01110,
    0b10001,
    0b00000,
    0b00000,
]

CHAR_HEART = [
    0b00000,
    0b01010,
    0b11111,
    0b11111,
    0b01110,
    0b00100,
    0b00000,
    0b00000,
]

CHAR_CHECK = [
    0b00000,
    0b00001,
    0b00010,
    0b10100,
    0b01000,
    0b00000,
    0b00000,
    0b00000,
]

CHAR_CROSS = [
    0b00000,
    0b10001,
    0b01010,
    0b00100,
    0b01010,
    0b10001,
    0b00000,
    0b00000,
]

CHAR_STAR = [
    0b00100,
    0b00100,
    0b11111,
    0b01110,
    0b11111,
    0b00100,
    0b00100,
    0b00000,
]

CHAR_TROPHY = [
    0b11111,
    0b11111,
    0b01110,
    0b00100,
    0b00100,
    0b01110,
    0b11111,
    0b00000,
]

CHAR_POINT = [
    0b00000,
    0b00100,
    0b01110,
    0b11111,
    0b01110,
    0b00100,
    0b00000,
    0b00000,
]

# Screen display (text and animations)
class SpielDisplay1602:
    """Kindgerechte 1602-Anzeige mit eigenen Pixel-Symbolen und Animationen."""

    def __init__(self, i2c=None, addr=ADDR, cols=16, rows=2):
        if i2c is None:
            i2c = I2C(1)
        self.cols = cols
        self.rows = rows
        self.lcd = LCD(addr, cols, rows, i2c=i2c)
        self.lcd.begin()
        self.lcd.backlight()
        self.lcd.no_cursor()
        self.lcd.no_blink()


        self.lcd.create_char(0, CHAR_SMILE)
        self.lcd.create_char(1, CHAR_SAD)
        self.lcd.create_char(2, CHAR_HEART)
        self.lcd.create_char(3, CHAR_CHECK)
        self.lcd.create_char(4, CHAR_CROSS)
        self.lcd.create_char(5, CHAR_STAR)
        self.lcd.create_char(6, CHAR_TROPHY)
        self.lcd.create_char(7, CHAR_POINT)

    def _print_at(self, col, row, text):
        self.lcd.set_cursor(col, row)
        self.lcd.print(text)

    # Start 
    def show_start(self):
        """Fröhlicher Start mit Smiley und Sternen."""
        self.lcd.clear()
        self._print_at(5, 0, "START")
        positions = [2, 5, 8, 11, 8, 5]
        for pos in positions:
            self._print_at(0, 1, "  " + chr(5) + "          " + chr(5) + "  ")
            self._print_at(pos, 1, chr(0) + " " + chr(2))
            sleep_ms(190)
        self._print_at(0, 1, "  " + (chr(0) + " " + chr(5) + " ") * 3)

    # Richtig
    def show_richtig(self):
        """Belohnungs-Animation mit Herz, Haken und Sternen."""
        self.lcd.clear()
        self._print_at(4, 0, "RICHTIG")
        for _ in range(3):
            self._print_at(0, 1, "  " + (chr(2) + " " + chr(3) + " " + chr(5) + " ") * 2)
            sleep_ms(220)
            self._print_at(0, 1, "  " + (chr(5) + " " + chr(2) + " " + chr(3) + " ") * 2)
            sleep_ms(220)
    
    # Falsch
    def show_falsch(self):
        """Sanfte Fehler-Animation mit traurigem Smiley und X."""
        self.lcd.clear()
        self._print_at(5, 0, "FALSCH")
        for _ in range(3):
            self._print_at(0, 1, "   " + (chr(1) + " " + chr(4) + " ") * 3)
            sleep_ms(230)
            self._print_at(0, 1, "                ")
            sleep_ms(170)
        self._print_at(0, 1, "   " + (chr(1) + " " + chr(4) + " ") * 3)

    # Ende
    def show_ende(self):
        """Abschluss-Animation mit Pokal, Sternen und Smiley."""
        self.lcd.clear()
        self._print_at(6, 0, "ENDE")
        for shift in range(6):
            line = [" "] * self.cols
            for i in range(0, self.cols, 5):
                idx = (i + shift) % self.cols
                line[idx] = chr(6)
            self._print_at(0, 1, "".join(line))
            sleep_ms(180)
        final = "  " + chr(5) + " " + chr(6) + " " + chr(0) + " " + chr(6) + " " + chr(5)
        self._print_at(0, 1, final + " " * (self.cols - len(final)))

    # Klick die Farben 
    def show_click_message(self, steps=6, delay_ms=140):
        """Zeigt 'Klick die Farben' mit wachsender/wandernder Punkt-Reihe (CHAR_POINT)."""
        self.lcd.clear()
        self._print_at(0, 0, "Klick die Farben")
        max_points = 8
        for step in range(steps):
            count = (step % max_points) + 1
            punkte = (chr(7) + " ") * count
            linie = ("  " + punkte + "                ")[: self.cols]
            self._print_at(0, 1, linie)
            sleep_ms(delay_ms)

if __name__ == "__main__":
    screen = SpielDisplay1602(i2c=bus)


while True:

    print("Press Start Button")

    while button_start.value() == 1:
        sleep_ms(50)
    level = 1 # reset level when start is pressed
    # Start screen
    screen.show_start()

    while level <= max_level:
        is_stopped = False
        length = level + 1
        sequence = generate_sequence(length) # Generates a sequence of colors that is one longer than the current level (level 1 -> length = 2)
        print(f"Level {level}: {sequence}")

        # Light up the sequence colors on the NeoPixel rings
        for color in sequence:
            fill_ring(light_colors[color]["on"], colors.index(color)) 
            sleep_ms(800)
            fill_ring(light_colors[color]["off"], colors.index(color)) 
            n.write() # Make changes visible
            sleep_ms(300)

        # Send the sequence to the second Arduino (button arduino)
        esp_manager.send_message(PEER, json.dumps(sequence))

        is_correct = False
        while True:
            if button_stop.value() == 0:
                print("Stop button pressed. Exiting the game.")
                is_stopped = True
                break
            host, message = esp_manager.get_message()
            # Check if a message was received
            if message:
                result_as_string = message.decode() # e.g. "{"is_correct": true}"
                result = json.loads(result_as_string) # e.g. {"is_correct": true}
                print(f"Received {result_as_string} from {host}")
                is_correct = result["is_correct"]
                break
            # If no message was received, wait for a short period before checking again
            print("No message received, waiting...")
            sleep_ms(500)

        if is_stopped:
            print("Game stopped by user.")
            break

        # Check if the received result is correct and update the level or regenerate the sequence
        if is_correct:
            screen.show_richtig()
            level += 1
        # If the result is incorrect, show the "Falsch" screen and regenerate the sequence for the current level
        else:
            screen.show_falsch()
            generate_sequence(length)

        sleep_ms(800)
        # If the maximum level is reached, show the "Ende" screen and exit the game loop
        if level > max_level:
            screen.show_ende()
            sleep_ms(1200)
            break

