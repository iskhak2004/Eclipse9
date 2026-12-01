"""
Utilities Module
Game Title: Eclipse-9: Shadows of ELYSIA

Shared input helpers used by every chapter. Keeping them here means
each chapter file does not need its own copy.

Author: Iskhak Narmatov
Course: CSS-225 (Programming Logic)
"""


def ask_choice(prompt, options):
    """Ask the player to pick one of several options.

    Parameters
    ----------
    prompt : str
        The question to display.
    options : tuple of str
        Valid lowercase answers, e.g. ("hide", "fight").

    Returns
    -------
    str
        The option the player typed.
    """
    choices_text = "/".join(options)
    while True:
        answer = input(f"{prompt} ({choices_text}): ").strip().lower()
        if answer in options:
            return answer
        print(f"Please type one of: {', '.join(options)}.")


def ask_yes_no(prompt):
    """Ask a yes/no question.

    Returns
    -------
    bool
        True for "yes", False for "no".
    """
    return ask_choice(prompt, ("yes", "no")) == "yes"
