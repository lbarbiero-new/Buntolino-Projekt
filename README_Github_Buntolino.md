<!--
=====================================================================
  PHYSICAL COMPUTING PROJECT – DOCUMENTATION TEMPLATE
=====================================================================
  How to use this template:
  1. Replace every [placeholder in square brackets] with your own content.
  2. Delete these instruction comments once you've filled a section.
     They are invisible on GitHub but still clutter the file.
  3. Keep the section order – reviewers look for things in the same place.
  4. Test your docs: could a classmate rebuild your project using ONLY
     this README and the files in this repo? If not, keep writing.
  See SUBMISSION_CHECKLIST.md before you hand in.
=====================================================================
-->

# Buntolino

<!-- One or two sentences: what is it, who is it for, why is it fun/useful?
     Then a hero image or GIF of the finished project. -->

Buntolino is a tool and a game for 1 player that helps children remember colors by having them press colors in given sequences, stimulating their memory while learning colors at the same time. It was built as part of the *Physical Computing* module at OST.

![Finished project](Buntolino%20photo/Buntolino_photo.jpeg)

▶️ **[Watch the demo video](docs/assets/video/demo.mp4)**
<!-- Show the project IN USE by real people, 30–90 s. Drag & drop the video into the
     README editor on github.com, or link YouTube/Vimeo.
     ⚠️ Do NOT link a school OneDrive/SharePoint folder – outsiders can't open it. -->

**Team:** Naya Zumstein, Leandro Barbiero, Lorena Canal    
**Course:** Physical Computing, OST – 1. Semester, 2026

<!-- Optional: offer a second language, e.g. [Deutsche Version](README_DE.md) -->

---

## Table of Contents

1. [Concept](#concept)
2. [How to Play / How to Use](#how-to-play--how-to-use)
3. [Key Interactions](#key-interactions)
4. [Requirements](#requirements)
5. [How to Build](#how-to-build)
6. [Code Overview](#code-overview)
7. [Credits & License](#credits--license)
8. [Feedback and Questions](#feedback-and-questions)

---

## Concept

<!-- Explain the IDEA, not the technology.
     - What problem, experience or feeling are you designing for?
     - Where did the idea come from? (Inspiration, references, existing games)
     - Who is the target audience and in which context is it used?
     - What makes it "physical"? Why is it better as an object than an app? -->

**Brief:** "Invent a game or redesign an existing one by developing an interaction that goes beyond the screen."

**Idea:** Lights with different colours appear in different orders and buttons with the same colours have to be clicked in the same order as those lights just lit up.

**Inspiration:** A game for children that is fun and instructive for them.

**Target audience & context:** Children (7 years or younger), intended duration: 3-10 mins

**Motivation:** We had several ideas, but children learning colours and improving their memory capacity was our favourite one.

**Goal of the user/player:** The user has to click the right buttons for the right colours in the right order. The user wins after 4 levels.

<!-- Optional: early sketches or a concept drawing help a lot. -->
![Concept Sketch](concept%20sketch/concept_picture.jpeg)
---

## How to Play / How to Use

<!-- Step-by-step from the user's perspective, from switching it on to the end.
     Write it so that someone who has never seen the project can use it. -->

1. **Start:** Switch on the on/off switch to on. The diplay now says START.
2. **Countdown:** Click the small blue Button on the right side below the small red button to start the game.
3. **Play:** Colours will now be shown from the LED-rings in an order. Press the same order on the big buttons below the lights. The game has up to 4 levels to play.
4. **Feedback:** If you pressed the right clolour order with the buttons, the screen will show "RICHTIG" (right) and it goes to the next level. If a wrong button was pressed the screen will show "FALSCH" (false) and repeats the same lvel once again. In between the game is loading, the screen will show "LOADING".
5. **End:** The game ends once you succeeded all 4 levels and it will show on the screen as "ENDE" (end).
6. **Reset:** If you want to start a new round switch off the on/off switch and than back on.

---

## Key Interactions

| # | User action (input) | Sensor / component | System response (output) |
| :- | :--- | :--- | :--- |
| 1 | Powers on the boards (`COM9` and `COM11`) | Power / ESP-NOW (`ESPNowManager`, `level_shift` on `D4`) | Initializes NeoPixel rings (`D5`), I2C LCD (`0x27`), and ESP-NOW link; waits for start button |
| 2 | Presses the start button (`button_start` on `A2`) | Dual button (`A2`) | Resets to Level 1, plays `show_start()`, generates a color sequence (`level + 1`), lights up the NeoPixel rings, and sends the sequence via ESP-NOW |
| 3 | Presses the 5 color buttons (`red`, `green`, `blue`, `yellow`, `orange`) in sequence | Color buttons (`A1`, `D5`, `D8`, `RX`, `A2` on `a2_buttons.py`) | Records the player's sequence, compares it with the target sequence, and sends `{"is_correct": true/false}` back to `a1_main.py` |
| 4 | Completes a level or makes a mistake | LCD display (`SpielDisplay1602` on `I2C` `D9`/`D8`) & NeoPixels | Shows `"RICHTIG"` animation and advances level (up to `max_level = 4`, then `"ENDE"`), or shows `"FALSCH"` animation and retries the level |
| 5 | Presses the stop button (`button_stop` on `A3`) | Dual button (`A3`) | Exits the current level loop early and returns to waiting for the start button |

**Design decisions:** The game uses bright NeoPixel color rings and custom pixel animations on the 1602 LCD to stay playful and easy to understand for young children, while keeping clear text labels (`START`, `RICHTIG`, `FALSCH`, `ENDE`, `Klick die Farben`) for older players and helpers. Because the dual-board ESP-NOW setup, LED animations, and LCD states already make the codebase substantial, audio output was left out to keep complexity manageable.

<!-- Project-specific content: if your project has content beyond the hardware
     (word lists, quiz questions, songs/melodies, levels, card decks…), add a
     section here explaining where it lives and how to change or extend it. -->
---

## Requirements

### Hardware

<!-- Full bill of materials. Be specific (exact model, not just "a sensor"),
     add a link where to buy it. A copy is in hardware/BOM.csv. -->

| Qty | Component | Notes / Link |
|-----|-----------|--------------|
| 2 | Arduino Nano ESP32 |  |
| 5 | Soldered Smart LED | [https://www.berrybase.ch/soldered-smart-led-ws2812b-ring7-7x-rgb-einzeln-adressierbar-neopixel-5v-oe23mm] |
| 5 | Arcade button 30mm (different lights) | [https://www.berrybase.ch/detail/019234a4ff1470b7957829b59cd38885] |
| 1 | Dual button |  |
| 1 | rocker switch, 1-pole, black, ON-OFF, IO labelling | [https://www.berrybase.ch/en/rocker-switch-1-pole-black-on-off-io-labelling] |
| 1 | USB-C power bank | |
| – | Jumper wires, Qwiic cables | |
| 1 | Screen I2C | |
| – | laser cut enclosure | see Laser cut parts |

### Software

- [MicroPython firmware for Arduino Nano ESP32 – version x.y](https://micropython.org/download/)
- [Arduino MicroPython Installer](https://labs.arduino.cc/en/labs/micropython-installer) (to flash the firmware)
- [Visual Studio Code](https://code.visualstudio.com/) with the [MicroPython for Arduino](https://github.com/ost-micropython-extension/micropython-for-arduino) extension (to upload code and install libraries)

## Libraries

| Library | Purpose | Source |
| :--- | :--- | :--- |
| `espnow_manager` (`ESPNowManager`) | Wireless communication between main and button board via ESP-NOW | Project helper / local module |
| `lcd_i2c` (`LCD`) | I2C LCD display driver for the 1602 screen (`0x27`) | Project helper / local module |
| `neopixel` | Control of the 35 addressable NeoPixel LEDs across 5 rings | Built into MicroPython |
| `machine`, `time`, `random`, `json` | GPIO pins, I2C bus, millisecond delays, random color sequences, JSON payloads | MicroPython standard / built-in modules |
---

## How to Build

<!-- Imagine a classmate with your parts on the table. Guide them through
     building it, in order, with photos. Number the steps. -->

### 1. Wiring

| Component | Component pin | Board pin |
| :--- | :--- | :--- |
| Screen I2C (`0x27`) | SDA | `D9` (COM9) |
| Screen I2C (`0x27`) | SCL | `D8` (COM9) |
| Dual button (Start) | Signal | `A2` (COM9) |
| Dual button (Stop) | Signal | `A3` (COM9) |
| NeoPixel strip (35 LEDs / 5 rings) | Data | `D5` (COM9) |
| Level shifter | Signal / Enable | `D4` (COM9) |
| Red button | Signal | `A1` (COM11) |
| Green button | Signal | `D5` (COM11) |
| Blue button | Signal | `D8` (COM11) |
| Yellow button | Signal | `RX` (COM11) |
| Orange button | Signal | `A2` (COM11) |

> ⚠️ All buttons use internal pull-up resistors (`Pin.PULL_UP`), so a pressed button reads `0`. Both boards communicate wirelessly via ESP-NOW using their configured `PEER` MAC addresses (`a1_main.py` on `COM9`, `a2_buttons.py` on `COM11`).[cite: 5, 6, 14]

## 2. Laser cut parts

| Part | File | Qty | Material | dimensions | Supports |
| :--- | :--- | :---: | :--- | :--- | :---: |
| Case bottom | [PDF](lasercutparts/Platte_3_300x80mm_Laser_1zu1%20(1).pdf) | 1 | PLA | 300x80x4 mm | No |
| Side wall 1 | [PDF](lasercutparts/Platte_1_150x80mm_Laser_1zu1%20(1).pdf) | 2 | PLA | 150x80x4 mm | no |
| Side wall 2 | [PDF](lasercutparts/Platte_2_300x88mm_Laser_1zu1_neu%20(1).pdf) | 2 | PLA | 300x88x4 mm | No |
| Roof | [PDF](lasercutparts/Platte_4_300x150mm_Laser_1zu1%20(1).pdf) | 1 | PLA | 300x150x4 mm | No |

**Source files:** Fusion 360

### Render of the enclosure

* [Case bottom (PDF)](lasercutparts/Platte_3_300x80mm_Laser_1zu1%20(1).pdf)
* [Side wall 1 (PDF)](lasercutparts/Platte_1_150x80mm_Laser_1zu1%20(1).pdf)
* [Side wall 2 (PDF)](lasercutparts/Platte_2_300x88mm_Laser_1zu1_neu%20(1).pdf)
* [Roof (PDF)](lasercutparts/Platte_4_300x150mm_Laser_1zu1%20(1).pdf)

### 3. Assembly

1. Laser cut all parts.
2. Clean them.
3. Colour them how you see fit.
4. Glue them together like a puzzle.
5. The roof is not glued together with the entire case.
6. Add all the tech to the case.

![Buntolino Build Guide](guide%20picture/buntolino_buildguide.jpeg)

## 4. Uploading the Code

1. Flash MicroPython onto both boards using the **Arduino MicroPython Installer**.
2. Open this repository in **VS Code** and connect the boards via USB.
3. Ensure the required MicroPython modules (`lcd_i2c`, `espnow_manager`, and built-in `neopixel`) are available on the boards.
4. Check the `PEER` MAC addresses in `micropython codes/a1_main.py` and `micropython codes/a2_buttons.py` so both boards address each other properly, and upload the files from `micropython codes/`:
   - Upload `micropython codes/a1_main.py` to the main board (**COM9**).
   - Upload `micropython codes/a2_buttons.py` to the button board (**COM11**).
5. Reset or power-cycle both boards so the scripts start running.

> 💡 While developing, use **Mount Folder** in VS Code to test changes from `micropython codes/` directly and **Run current file** to run a script on the connected board.

| Setting / Constant | File | Value / Default | Description |
| :--- | :--- | :--- | :--- |
| `PEER` | `micropython codes/a1_main.py` | `"3c 84 27 c3 30 84"` | MAC address of the button board (COM11) |
| `PEER` | `micropython codes/a2_buttons.py` | `"dc da 0c 3c 12 28"` | MAC address of the main board (COM9) |
| `max_level` | `micropython codes/a1_main.py` | `4` | Maximum number of levels (`sequence` length is `level + 1`) |
| `ADDR` | `micropython codes/a1_main.py` | `0x27` | I2C address of the 1602 LCD display (`sda=D9`, `scl=D8`) |

---
## Code

- [Main (`a1_main.py`)](micropython%20codes/a1_main.py)
- [Buttons (`a2_buttons.py`)](micropython%20codes/a2_buttons.py)

## Code Overview

```text
micropython codes/
├── a1_main.py      # Main controller (COM9): NeoPixel sequences, I2C LCD display & ESP-NOW sender
└── a2_buttons.py   # Button unit (COM11): reads 5 color buttons & sends guess result via ESP-NOW
```

**Program flow:** [Describe in a few sentences: what happens on start-up, how the main loop works, how input is read (polling, interrupts, async), how states change.]

### How it works

- **Main controller (`a1_main.py`):** Runs on the primary board (`COM9`) and controls the game flow from start button (`A2`) and stop button (`A3`) up to `max_level = 4` (with sequence length `level + 1`). It generates random color sequences, plays them on the LEDs, waits for the result from the button board, and updates the level or game-over state.

- **Button unit (`a2_buttons.py`):** Runs on the second board (`COM11`) and listens for incoming color sequences via ESP-NOW. It reads the five physical color buttons (`red`, `green`, `blue`, `yellow`, `orange` on `A1`, `D5`, `D8`, `RX`, `A2`), records the player's inputs in order, compares them against the target sequence, and sends `is_correct` back to the main controller.

- **ESP-NOW wireless communication (`ESPNowManager`):** Connects both boards wirelessly using their MAC addresses so the main controller can send the current color sequence as JSON and receive whether the player's guess was right or wrong without wired serial cables between the two boards.

- **LED rings & level shifter (`neopixel` & `level_shift`):** Uses a `neopixel` strip of `35` LEDs (`5` rings of `7` LEDs each on pin `D5`) powered/shifted through pin `D4` (`level_shift`). Each ring represents one of the five colors with dim idle (`off`) and bright active (`on`) states to show the sequence step by step.

- **I2C LCD display (`I2C`, `LCD` & `SpielDisplay1602`):** Communicates over I2C (`sda=D9`, `scl=D8`, address `0x27`) using `LCD` and the `SpielDisplay1602` helper class. It defines custom pixel icons (such as smiley, sad face, heart, check, cross, star, trophy, and point) and shows animations for start, prompt, right/wrong feedback, and completion.
```

---

## Credits & License

- Thanks to Simon Ott with helping lasering the case and helping in general in the project.
- Thanks to Leandro, Lorena, Naya for making this project.

This project is licensed under the [MIT License](LICENSE). <!-- or choose another: https://choosealicense.com -->

---

## Feedback and Questions

Thank you for using our guide.
