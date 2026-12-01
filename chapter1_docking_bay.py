"""
Chapter 1 Module: Docking Bay
Game Title: Eclipse-9: Shadows of ELYSIA

Based on the Chapter 1 flowchart (Milestone 2).

Author: Iskhak Narmatov
Course: CSS-225 (Programming Logic)
"""

from utils import ask_yes_no


def play_chapter_1(player):
    """Play Chapter 1: Docking Bay.

    - Player chooses whether to examine the cargo crates
      (supplies give extra ammo for Chapter 2).
    - Player chooses whether to access the terminal. Per the flowchart,
      refusing leaves the door locked and loops back to the terminal.

    Parameters
    ----------
    player : Player
        The player object shared across all chapters.

    Returns
    -------
    int
        The next chapter number (2).
    """
    player.current_chapter = 1
    print("\n=== CHAPTER 1: DOCKING BAY ===")
    print("The silence of space presses against the hull as Ava steps into the docking bay.")
    print("Flickering lights reveal damaged drones and scattered cargo crates.\n")

    if ask_yes_no("Do you want Ava to examine the cargo crates?"):
        print("\nAva searches the crates and finds extra supplies, ammo and a damaged log device.")
        player.add_item("supplies")
        player.add_item("log entry")
        player.add_ammo(3)
    else:
        print("\nAva ignores the crates and moves on with no extra supplies.")

    # Loop: the door stays locked until the terminal is accessed.
    print("\nA terminal flickers at the far end of the docking bay.")
    while not player.elysia_awake:
        if ask_yes_no("Do you want Ava to access the docking bay terminal?"):
            print("\nThe terminal boots up. An unfamiliar AI voice whispers: 'ELYSIA online.'")
            print("Doors to the deeper parts of the station unlock.")
            player.elysia_awake = True
        else:
            print("\nAva wanders the docking bay. Every door is sealed.")
            print("The terminal is the only thing still powered...")

    print("\nAva moves toward the door leading out of the docking bay...")
    return 2


if __name__ == "__main__":
    from player import Player
    test_player = Player()
    print("Next chapter:", play_chapter_1(test_player))
    test_player.show_status()
