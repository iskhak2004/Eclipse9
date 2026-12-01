"""
Chapter 2 Module: Crew Corridor / Quarters
Game Title: Eclipse-9: Shadows of ELYSIA

Based on the Chapter 2 flowchart (Milestone 2).

Author: Iskhak Narmatov
Course: CSS-225 (Programming Logic)
"""

from utils import ask_choice, ask_yes_no


def play_chapter_2(player):
    """Play Chapter 2: Crew Corridor / Quarters.

    - Player chooses to hide from or fight the security bots.
    - The fight outcome depends on ammo (Player.can_win_fight);
      a win gives the SECURITY BADGE, a loss forces Ava to hide.
    - Player chooses whether to read the captain's logs.

    Parameters
    ----------
    player : Player
        The player object shared across all chapters.

    Returns
    -------
    int
        The next chapter number (3).
    """
    player.current_chapter = 2
    print("\n=== CHAPTER 2: CREW CORRIDOR ===")
    print("A cold mist hangs in the corridor. Red warning lights flash along the walls.")
    print("A low mechanical voice whispers: 'Welcome back.'")
    print("Malfunctioning security bots patrol the area.\n")

    choice = ask_choice("Will Ava HIDE from the bots or FIGHT them?", ("hide", "fight"))

    if choice == "hide":
        print("\nAva slips into a maintenance shaft and moves slowly behind cover.")
        print("She reaches the elevator lobby safely but without extra gear.")
    else:
        print(f"\nAva raises her weapon and engages the bots. (Ammo: {player.ammo})")
        if player.can_win_fight():
            print("Sparks fly as the last bot falls. Ava finds a badge in the debris.")
            player.add_item("security badge")
        else:
            print("She runs out of ammo too soon. Ava retreats into a maintenance shaft.")
            print("She reaches the elevator lobby safely but without a badge.")
        player.ammo = 0

    print("\nAva arrives at the elevator lobby. A door to the captain's quarters is half-open.")
    if ask_yes_no("Should Ava enter the captain's quarters and read the logs?"):
        print("\nInside, Ava finds the captain's logs and learns more about the station's AI.")
        print("Its full name is ELYSIA. The logs hint at a failed experiment.")
        player.captains_logs_read = True
    else:
        print("\nAva ignores the captain's quarters and stays focused on the elevator.")

    print("\nAva steps into the elevator. It begins to descend toward the station's core...")
    return 3


if __name__ == "__main__":
    from player import Player
    test_player = Player()
    print("Next chapter:", play_chapter_2(test_player))
    test_player.show_status()
