"""
Main Module (entry point)
Game Title: Eclipse-9: Shadows of ELYSIA

Run this file to start the game:  python main.py

Creates the Player object and runs the chapters in order. Each chapter
function returns the number of the next chapter (or None when the game
ends), so loops and alternate endings are handled in one place.

Author: Iskhak Narmatov
Course: CSS-225 (Programming Logic)
"""

from player import Player
from chapter1_docking_bay import play_chapter_1
from chapter2_crew_quarters import play_chapter_2
from chapter3_hybrid_survivor import play_chapter_3
from chapter4_core_chamber import play_chapter_4
from chapter5_aftermath import play_chapter_5

GAME_TITLE = "ECLIPSE-9: SHADOWS OF ELYSIA"

# Maps chapter number -> chapter function
CHAPTERS = {
    1: play_chapter_1,
    2: play_chapter_2,
    3: play_chapter_3,
    4: play_chapter_4,
    5: play_chapter_5,
}


def show_intro():
    """Print the title screen and story setup."""
    print("=" * 50)
    print(GAME_TITLE.center(50))
    print("=" * 50)
    print("You are Lieutenant Ava Kross, pilot and engineer.")
    print("A distress signal from Eclipse-9, a research colony orbiting")
    print("Jupiter that vanished ten years ago, has pulled you here.")
    print("You wake from hypersleep. Your ship is docked. No crew in sight.")


def run_game():
    """Run one full play-through of the game."""
    player = Player()
    show_intro()

    next_chapter = 1
    while next_chapter is not None:
        next_chapter = CHAPTERS[next_chapter](player)

    player.show_status()
    print(f"\nGAME OVER - ending: {player.ending}")


def main():
    """Start the game and offer to play again."""
    try:
        while True:
            run_game()
            again = input("\nPlay again? (yes/no): ").strip().lower()
            if again != "yes":
                print("Thanks for playing!")
                break
    except (KeyboardInterrupt, EOFError):
        print("\n\nGame exited. Thanks for playing!")


if __name__ == "__main__":
    main()
