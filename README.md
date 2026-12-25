# The Adventure Begins

A small 2D combat game built with Python and Pygame. Move the player around the screen, attack the approaching enemy, and watch both characters' health bars.

## Requirements

- Python 3.13 or a compatible Python version
- Pygame 2.6.1 (listed in `requirements.txt`)

## Setup and run

Create and activate a virtual environment, install the dependency, then launch the game:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

On macOS or Linux, activate the environment with `source .venv/bin/activate` instead.

## Controls and gameplay

- **Arrow keys:** Move the player.
- **Space:** Attack the enemy when it is within the player's 300-pixel attack range.
- The enemy follows the player and attacks within 200 pixels, with a 1.5-second cooldown between attacks.
- A yellow line briefly shows each successful attack. Health bars at the top of the screen show remaining health.
- The game displays a win or loss message when either character runs out of health. Close the window to exit.

## Project structure

```text
assets/images/       Character images and window icon
entities/            Character, player, and enemy classes
main.py              Game setup, input, update, and drawing loop
requirements.txt     Python dependencies
```
