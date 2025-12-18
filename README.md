# Christmas Tree Animation

A festive terminal-based Christmas tree animation with colorful blinking lights. This repository contains two Python scripts that display animated ASCII art Christmas trees in your terminal.

```
        *
       ***
      *****
     *******
    *********
   ***********
  *************
 ***************
*****************
       |||
       |||
```

## Scripts

### 1. christmas_tree_script.py

An animated Christmas tree with colorful blinking lights that displays song lyrics typing out character by character next to the tree.

Features:

- Christmas tree with randomly colored blinking lights
- Animated text that types out song lyrics
- Blinking cursor effect
- Synchronized animations

### 2. just_the_christmas_tree.py

A simpler version that displays just the animated Christmas tree with blinking lights, without the lyrics.

Features:

- Christmas tree with randomly colored blinking lights
- Clean, minimal animation

## Requirements

- Python 3.x
- A terminal that supports ANSI escape codes (most modern terminals do)

## How to Run

### Running the full version with lyrics:

```bash
python christmas_tree_script.py
```

### Running just the tree animation:

```bash
python just_the_christmas_tree.py
```

## Stopping the Animation

Press `Ctrl+C` to stop either script and return to your normal terminal.

## How It Works

Both scripts use ANSI escape codes to:

- Position the cursor at specific locations in the terminal
- Apply colors to the tree's lights
- Clear the screen and hide/show the cursor
- Create smooth animations by updating frames in a loop

The tree is made of ASCII asterisks (`*`) that are randomly colored from a palette of red, green, yellow, blue, magenta, cyan, and white to create a festive light display.

## Notes

- The scripts will clear your terminal screen when running
- Best viewed in a terminal window with a dark background
- The cursor is hidden during the animation and restored when you exit
