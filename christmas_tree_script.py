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
green = '\033[92m'
white = '\033[97m'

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

lyrics = [
    "A face-on lover",
    "With a fire in his heart",
    "A man undercover",
    "But you tore me apart",
    "",
    "oh-ooh",
    "",
    "Now I've found a real love",
    "You'll never fool me again",
]

keep_running = True
current_char = 0
current_line = 0
pause_counter = 0
initial_delay = 20  # Wait ~1.5 seconds before starting lyrics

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

def draw_lyrics(show_cursor=True):
    global current_char, current_line

    # Starting position for lyrics (row 5, column 25)
    start_row = 5
    start_col = 25

    # Don't exceed the number of lyrics
    lines_to_draw = min(current_line + 1, len(lyrics))

    for i in range(lines_to_draw):
        print(f'\033[{start_row + i};{start_col}H', end='')
        if i < current_line and i < len(lyrics):
            # Draw complete previous lines (with extra space to clear old cursor)
            print(green + lyrics[i] + reset + ' ' * 5, end='')
        elif i < len(lyrics):
            # Draw current line up to current_char with cursor
            text = lyrics[i][:current_char]
            cursor = white + '_' + reset if show_cursor and current_line < len(lyrics) else ' '
            print(green + text + cursor + reset + ' ' * 10, end='')

    sys.stdout.flush()

def blink_loop():
    global keep_running, current_char, current_line, pause_counter, initial_delay

    print('\033[2J\033[?25l')

    frame_count = 0

    try:
        while keep_running:
            # Only update tree colors every 3 frames for slower blinking
            if frame_count % 3 == 0:
                draw_tree_at_position()

            # Blink cursor every 3 frames
            show_cursor = (frame_count // 3) % 2 == 0
            draw_lyrics(show_cursor)

            # Wait for initial delay before starting lyrics
            if initial_delay > 0:
                initial_delay -= 1
            # Update lyrics typing effect every frame (fast)
            elif current_line < len(lyrics):
                if pause_counter > 0:
                    # Pause between lines
                    pause_counter -= 1
                else:
                    current_char += 1  # Add 1 character per frame
                    if current_char > len(lyrics[current_line]):
                        current_line += 1
                        current_char = 0
                        if current_line < len(lyrics):
                            # Special 2-second pause before "oh-ooh" (line 4)
                            if current_line == 4:
                                pause_counter = 25  # 2 seconds
                            else:
                                pause_counter = 5

            frame_count += 1
            time.sleep(0.08)  # Fast frame rate for smooth typing
    except KeyboardInterrupt:
        print('\033[?25h\033[2J\033[H')
        keep_running = False

if __name__ == "__main__":
    blink_loop()
