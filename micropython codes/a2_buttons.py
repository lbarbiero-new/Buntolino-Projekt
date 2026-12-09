
# THIS IS THE BUTTON FILE THAT SHOULD BE RUN ON COM11 !

# imports
from machine import Pin
from time import sleep_ms
from espnow_manager import ESPNowManager
import json 


# button colors and pins
colors = ["red", "green", "blue", "yellow", "orange"]
buttons = [Pin("A1", Pin.IN, Pin.PULL_UP), Pin("D5", Pin.IN, Pin.PULL_UP), Pin("D8", Pin.IN, Pin.PULL_UP), Pin("RX", Pin.IN, Pin.PULL_UP), Pin("A2", Pin.IN, Pin.PULL_UP)]


# Adress of the first arduino (main arduino) for ESP-NOW communication (MAC address of the Arduino)
PEER = "dc da 0c 3c 12 28"

esp_manager = ESPNowManager()
my_mac = esp_manager.start()
print(f"My MAC address: {my_mac}")
print("Waiting for a message...")


while True:
    print("Waiting for a message...")
    host, message = esp_manager.get_message()
    # If no message was received, wait for a short period before checking again
    if not message:
        print("No message received, waiting...")
        sleep_ms(500)
        continue

    # if message was received read sent sequence
    sequence_as_string = message.decode() # e.g. "["red", "green", "blue"]"
    sequence = json.loads(sequence_as_string) # e.g. ["red", "green", "blue"]
    print(f"Received {sequence_as_string} from {host}")

    # checks which button was pressed and adds it to the "guess" list
    length = len(sequence)
    guess = []
    while len(guess) < length:
        for index, button in enumerate(buttons):
            if button.value() == 0:  # Button pressed
                color = colors[index]
                guess.append(color)
                print(f"Button {color} pressed!")
                sleep_ms(500)

    print(f"User guessed: {guess}")

    # check if the user guessed the sequence correctly and send either the message "True" or "False" if they guessed incorrectly
    if guess == sequence:
        print("User guessed the correct sequence!")
        esp_manager.send_message(PEER, json.dumps({ "is_correct": True })) 
    else:
        print("User guessed the wrong sequence.")
        esp_manager.send_message(PEER, json.dumps({ "is_correct": False })) 