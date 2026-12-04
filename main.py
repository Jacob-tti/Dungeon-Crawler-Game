"""
Jacob Barsotti

This is a text-based Dungeon Crawler game
"""
# imports
from character_start_up import create_character
from display import show_banner, type_out, blank_line, color, menu
from location import Forest
from game import play

width = 60

def title_screen():
    show_banner()
    while True:
        choice = input("> ")
        if choice.lower() == 'start':
            blank_line()
            type_out(color("Welcome Traveler what is your name?", "blue"))
            name = input("> ")
            blank_line()

            character = create_character(name)
            return character
        
        elif choice.lower() == 'quit':
            type_out("Goodbye!")
            break

        else:
            print("Please enter a Valid choice ('start' or 'quit')")



def main():
    character = title_screen()
    if character is None:
        return
    forest = Forest()
    type_out(color(f"I hope you have what it takes to enter the Dungeon {character.name}.", "blue"))
    type_out(color(f"The trip ahead is long and hard, you better head for the {forest.name} ({forest.type})", "blue"))
    play(character, forest)
    

if __name__ == "__main__":
    main()