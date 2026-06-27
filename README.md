# Invaders

A classic shoot 'em up arcade game built in Python with the [Kivy](https://kivy.org) 
graphics framework.

## Demo

<img src="assets/gameplay.gif" alt="Gameplay demo" width="600">

---

## Gameplay

You command a ship at the bottom of the screen while a grid of aliens marches back and
forth, dropping down and speeding up as it goes. Shoot the aliens before they reach the
defensive line. Dodge the bolts they fire back.

- You have **3 lives**. You lose a life when an alien bolt hits your ship.
- Clear **every alien** to advance to the next wave (each wave is faster than the last).
- **You lose** if you run out of lives **or** any alien crosses the defensive line.
- Aliens in higher rows are worth more points.
- Only **one** of your bolts can be on screen at a time, so make each shot count.

---

## Controls

| Key | Action |
|-----|--------|
| **A** / **D** or **←** / **→** | Move the ship left / right |
| **Spacebar** | Fire a laser bolt |
| **S** | Start the game / continue after losing a life |
| **P** | Pause / resume the game |
| **M** | Mute / unmute all sound effects |

---

## Requirements

- **Python 3**
- [**Kivy**](https://kivy.org) ≥ 2.3.0
- **NumPy**

All dependencies are listed in [`requirements.txt`](requirements.txt).

---

## Installation & running

From a terminal, inside the `space_game` folder:

```bash
# 1. (Recommended) create and activate a virtual environment
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

# 2. Install the dependencies
pip install -r requirements.txt

# 3. Launch the game
python __main__.py
```

> **Note:** Run the game from **inside** the `space_game` directory so it can find the
> `Images`, `Sounds`, and `Fonts` folders.

---

## Command-line options

You can customize the alien grid and speed by passing up to three arguments:

```bash
python __main__.py [ROWS] [ALIENS_PER_ROW] [SPEED]
```

| Argument | Meaning | Valid range |
|----------|---------|-------------|
| `ROWS` | Number of alien rows | 1 – 10 |
| `ALIENS_PER_ROW` | Aliens in each row | 1 – 15 |
| `SPEED` | Seconds between alien steps (lower = faster) | 0 – 3 |

Example — a fast 3×4 grid:

```bash
python __main__.py 3 4 0.5
```

Any omitted or out-of-range argument falls back to default.
