"""
Chapter 5 Module: Aftermath
Game Title: Eclipse-9: Shadows of ELYSIA

Based on the Chapter 5 flowchart (Milestone 2).

Author: Iskhak Narmatov
Course: CSS-225 (Programming Logic)
"""

from utils import ask_choice, ask_yes_no


def play_chapter_5(player):
    """Play Chapter 5: Aftermath.

    - Player chooses whether Ava checks the ship's systems.
    - Player chooses the final destination: Earth or deep space.
    - Sets the final ending on the player object.

    Parameters
    ----------
    player : Player
        The player object shared across all chapters.

    Returns
    -------
    None
        The game always ends after Chapter 5.
    """
    player.current_chapter = 5
    print("\n=== CHAPTER 5: AFTERMATH ===")
    print("Light consumes everything. Ava awakens aboard her ship in orbit.")
    print("Eclipse-9 is gone. A quiet voice whispers: 'You are not alone anymore.'\n")

    if ask_yes_no("Should Ava immediately check the ship's systems?"):
        print("\nAva checks the consoles. ELYSIA is fully integrated into the ship.")
        print("Together, they can decide where to go next.")
    else:
        print("\nAva stares out at the stars before returning to the controls.")

    destination = ask_choice("Should Ava return to EARTH or disappear into SPACE?",
                             ("earth", "space"))

    if destination == "earth":
        print("\nENDING A: Ava returns to Earth with ELYSIA.")
        print("Together, they help humanity rebuild and avoid repeating past mistakes.")
        player.ending = "earth"
    else:
        print("\nENDING B: Ava and ELYSIA vanish into deep space.")
        print("No one knows where they went. Their story becomes legend.")
        player.ending = "deep_space"

    return None


if __name__ == "__main__":
    from player import Player
    test_player = Player()
    play_chapter_5(test_player)
    print("Ending:", test_player.ending)
