"""
Chapter 4 Module: The Core Chamber
Game Title: Eclipse-9: Shadows of ELYSIA

Based on the Chapter 4 flowchart (Milestone 2).

Author: Iskhak Narmatov
Course: CSS-225 (Programming Logic)
"""

from utils import ask_choice, ask_yes_no


def play_chapter_4(player):
    """Play Chapter 4: The Core Chamber.

    - With the data chip, Ava can connect it, which unlocks MERGE.
    - Without a connected chip, the only option is to destroy the core
      or go back to Chapter 3 to find the hybrid again (loop).
    - DESTROY ends the game here; MERGE continues to Chapter 5.

    Parameters
    ----------
    player : Player
        The player object shared across all chapters.

    Returns
    -------
    int or None
        5 to continue, 3 to loop back, or None if the game ended.
    """
    player.current_chapter = 4
    print("\n=== CHAPTER 4: THE CORE CHAMBER ===")
    print("The door opens onto a vast chamber. ELYSIA's core pulses like a beating heart.")
    print("Voices of the lost crew echo through the comms.\n")

    if player.has_item("security badge"):
        print("Ava's security badge opens the containment pods' service panel.")

    chip_connected = False
    if player.has_data_chip:
        print("Ava feels the weight of the DATA CHIP in her hand.")
        if ask_yes_no("Should Ava connect the data chip to ELYSIA's core?"):
            print("\nThe chamber lights flare as the chip interfaces with the AI.")
            chip_connected = True
        else:
            print("\nAva keeps the chip in her pocket. The core remains unstable.")

    if chip_connected:
        if player.captains_logs_read:
            print("Ava speaks the AI's full name. 'ELYSIA... I know what they did to you.'")
        choice = ask_choice("Should Ava DESTROY the core or MERGE with ELYSIA?",
                            ("destroy", "merge"))
        if choice == "merge":
            print("\nThe chip bridges Ava's mind and ELYSIA.")
            print("They merge, forming something new: not human, not machine, but both.")
            return 5
        destroy_core(player)
        return None

    # No chip connected
    print("Without a way to stabilize ELYSIA, destroying the core is the only option here.")
    if ask_yes_no("Should Ava destroy the core now?"):
        destroy_core(player)
        return None

    print("\nAva hesitates. She needs something to reach ELYSIA.")
    print("She heads back up the shaft to find the hybrid survivor...")
    return 3


def destroy_core(player):
    """Overload the core and set the destroyed-station ending."""
    print("\nAva overloads the core. The station begins to tear itself apart.")
    print("She barely escapes as Eclipse-9 explodes behind her.")
    print("\nENDING C: The mystery of Eclipse-9 dies with the station.")
    player.ending = "station_destroyed"


if __name__ == "__main__":
    from player import Player
    test_player = Player()
    test_player.has_data_chip = True
    test_player.add_item("data chip")
    print("Next chapter:", play_chapter_4(test_player))
    test_player.show_status()
