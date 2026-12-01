"""
Chapter 3 Module: The Hybrid Survivor
Game Title: Eclipse-9: Shadows of ELYSIA

Based on the Chapter 3 flowchart (Milestone 2).

Author: Iskhak Narmatov
Course: CSS-225 (Programming Logic)
"""

from utils import ask_choice, ask_yes_no


def play_chapter_3(player):
    """Play Chapter 3: The Hybrid Survivor.

    - Player chooses to talk to, attack, or run from the hybrid.
    - If Ava talks, she may accept or refuse the DATA CHIP.
    - Attacking or running means no chip (alternate route to Chapter 4).

    Parameters
    ----------
    player : Player
        The player object shared across all chapters.

    Returns
    -------
    int
        The next chapter number (4).
    """
    player.current_chapter = 3
    print("\n=== CHAPTER 3: THE HYBRID SURVIVOR ===")
    print("The elevator shudders to a stop mid-descent. Lights flicker.")
    print("A distorted face appears: half flesh, half machine.\n")

    choice = ask_choice("Will Ava TALK to the hybrid, ATTACK, or RUN?",
                        ("talk", "attack", "run"))

    if choice == "talk":
        print("\nThe hybrid explains that ELYSIA was twisted by a failed experiment.")
        print("It warns Ava not to simply shut the AI down.")
        print("It offers her a DATA CHIP that may control or heal the AI.")
        if ask_yes_no("Does Ava accept the data chip?"):
            print("\nAva takes the chip carefully and thanks the hybrid.")
            player.has_data_chip = True
            player.add_item("data chip")
        else:
            print("\nAva refuses the chip, unsure whether to trust the hybrid.")
    elif choice == "attack":
        print("\nAva strikes first. The hybrid escapes through a maintenance tunnel.")
        print("Ava is left without a data chip and forced to take an alternate route.")
    else:
        print("\nAva pries the elevator doors open and climbs down the shaft.")
        print("She never hears what the hybrid had to say.")

    print("\nOne way or another, Ava makes her way toward the AI's core chamber...")
    return 4


if __name__ == "__main__":
    from player import Player
    test_player = Player()
    print("Next chapter:", play_chapter_3(test_player))
    test_player.show_status()
