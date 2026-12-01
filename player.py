"""
Player Module
Game Title: Eclipse-9: Shadows of ELYSIA

Defines the Player class, which holds everything the game needs to
remember about Lieutenant Ava Kross as she moves from chapter to chapter
(inventory, story flags, ammo, current chapter and ending).

Author: Iskhak Narmatov
Course: CSS-225 (Programming Logic)
"""


class Player:
    """Represents the player character, Lieutenant Ava Kross.

    Attributes
    ----------
    name : str
        The character's name.
    ammo : int
        Rounds of ammunition. Used in the Chapter 2 bot fight.
    inventory : list
        Items Ava has collected (e.g. "supplies", "security badge").
    has_data_chip : bool
        True if Ava accepted the data chip from the hybrid (Chapter 3).
    elysia_awake : bool
        True if Ava reactivated ELYSIA at the terminal (Chapter 1).
    captains_logs_read : bool
        True if Ava read the captain's logs (Chapter 2).
    current_chapter : int
        The chapter Ava is currently in.
    ending : str or None
        Ending code once the game is over, otherwise None.
    """

    STARTING_AMMO = 2
    AMMO_NEEDED_TO_WIN = 3

    def __init__(self, name="Lieutenant Ava Kross"):
        """Create a new player with default starting values."""
        self.name = name
        self.ammo = Player.STARTING_AMMO
        self.inventory = []
        self.has_data_chip = False
        self.elysia_awake = False
        self.captains_logs_read = False
        self.current_chapter = 1
        self.ending = None

    def add_item(self, item):
        """Add an item to the inventory if it is not already there."""
        if item not in self.inventory:
            self.inventory.append(item)
            print(f"[+] {item.upper()} added to inventory.")

    def has_item(self, item):
        """Return True if the item is in the inventory."""
        return item in self.inventory

    def add_ammo(self, amount):
        """Increase ammo by the given amount."""
        self.ammo += amount
        print(f"[+] Ammo +{amount} (total: {self.ammo}).")

    def can_win_fight(self):
        """Return True if Ava has enough ammo to defeat the security bots."""
        return self.ammo >= Player.AMMO_NEEDED_TO_WIN

    def show_status(self):
        """Print a short summary of the player's current state."""
        items = ", ".join(self.inventory) if self.inventory else "empty"
        print("\n----- STATUS -----")
        print(f"Name:      {self.name}")
        print(f"Chapter:   {self.current_chapter}")
        print(f"Ammo:      {self.ammo}")
        print(f"Inventory: {items}")
        print(f"Data chip: {'yes' if self.has_data_chip else 'no'}")
        print("------------------")

    def is_game_over(self):
        """Return True once an ending has been reached."""
        return self.ending is not None
