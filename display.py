import time
import sys

RESET = "\033[0m"

COLORS = {
    "bold": "\033[1m",
    "red": "\033[31m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "blue": "\033[34m",
    "magenta": "\033[35m",
    "cyan": "\033[36m",
    "white": "\033[37m",
}

def color(text, name):
    return f"{COLORS[name]}{text}{RESET}"

def type_out(text, delay = 0.04):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def blank_line():
    print()

def menu():
    print("""1. Attack   2. Cast Spell   3. Use Item   4. Run Away   
    5. Inspect   6. Change Equipment   7. Check Stats""")

def show_banner():
    width = 60
    print()
    print(color("+" + "-" * (width - 2) + "+", "yellow"))
    print(color("|" + "Welcome to Dungeon Crawler!!!".center(width - 2) + "|", "yellow"))
    print(color("+" + "-" * (width - 2) + "+", "yellow"))
    print()
    print(color("Start".ljust(5).center(width), "yellow"))
    print(color("Quit".ljust(5).center(width), "yellow"))
    print()
    type_out(color("Please select an option (type)", "yellow"))  # change this if you add more options in start menu