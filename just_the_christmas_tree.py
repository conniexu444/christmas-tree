import time
import random
import sys

colors = [
    '\033[91m',  # Red
    '\033[92m',  # Green
    '\033[93m',  # Yellow
    '\033[94m',  # Blue
    '\033[95m',  # Magenta
    '\033[96m',  # Cyan
    '\033[97m',  # White
]
reset = '\033[0m'

tree = [
    "        *        ",
    "       ***       ",
    "      *****      ",
    "     *******     ",
    "    *********    ",
    "   ***********   ",
    "  *************  ",
    " *************** ",
    "*****************",
    "       |||       ",
    "       |||       ",
]

keep_running = True

def draw_tree_at_position():
    for i, line in enumerate(tree):
        print(f'\033[{i+2};1H', end='')
        colored_line = ""
        for char in line:
            if char == '*':
                colored_line += random.choice(colors) + char + reset
            else:
                colored_line += char
        print(colored_line + ' ' * 20, end='')
    sys.stdout.flush()

def blink_loop():
    global keep_running

    # Clear screen and hide cursor
    print('\033[2J\033[?25l')

    try:
        while keep_running:
            draw_tree_at_position()
            time.sleep(0.2)
    except KeyboardInterrupt:
        # Show cursor again and clear screen
        print('\033[?25h\033[2J\033[H')
        keep_running = False

if __name__ == "__main__":
    blink_loop()
