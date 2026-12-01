===============================================================================
 ECLIPSE-9: SHADOWS OF ELYSIA
 Technical Documentation
===============================================================================
 Author:      Iskhak Narmatov
 Course:      CSS-225 (Programming Logic), National Louis University
 Instructor:  Antonio Tovar
 Version:     1.0 (Final Project)
 Date:        December 2026
-------------------------------------------------------------------------------

1. PROJECT SUMMARY
-------------------------------------------------------------------------------
Eclipse-9: Shadows of ELYSIA is a text-based, choice-driven sci-fi mystery
adventure game played in the terminal. The player is Lieutenant Ava Kross,
who answers a distress signal from Eclipse-9, a research colony orbiting
Jupiter that vanished ten years ago. Across five chapters the player explores
the station, collects items, meets a hybrid survivor, and decides whether to
destroy or merge with the station's AI, ELYSIA.

There are three endings:
  A - "earth"             Ava merges with ELYSIA and returns to Earth.
  B - "deep_space"        Ava merges with ELYSIA and vanishes into space.
  C - "station_destroyed" Ava overloads the core and destroys the station.


2. WHERE THE CODE IS HOSTED
-------------------------------------------------------------------------------
GitHub repository:
  https://github.com/iskhak2004/Eclipse9

The repository holds the unzipped source files listed in section 9. The
submission zip (Eclipse9.zip) holds the same files plus this readme.txt.

To get a copy:
  git clone https://github.com/iskhak2004/Eclipse9.git
or use "Code > Download ZIP" on the GitHub page.


3. EXTERNAL SERVICES
-------------------------------------------------------------------------------
None. The game does not use any network services, APIs, databases, or
third-party packages. It runs entirely offline and saves nothing to disk.


4. LANGUAGES AND TECHNOLOGIES
-------------------------------------------------------------------------------
  - Language:   Python 3 (standard library only)
  - Interface:  Command line / terminal (text input and output)
  - Python features used:
      * A class (Player) to hold game state
      * Modules and "import" statements (one file per chapter)
      * Functions with parameters and return values
      * Dictionaries (chapter lookup table in main.py)
      * Lists (inventory), booleans (story flags), loops, if/elif/else
      * f-strings for formatted output
      * try/except to exit cleanly on Ctrl+C
  - Version control / hosting: Git and GitHub


5. SYSTEM REQUIREMENTS AND SUPPORTED APPLICATIONS
-------------------------------------------------------------------------------
  - Python 3.8 or newer (tested on Python 3.12). Python 2 is NOT supported.
  - Operating systems: Windows 10/11, macOS, Linux.
  - Any terminal that can run Python:
      * Windows: Command Prompt, PowerShell, or Windows Terminal
      * macOS / Linux: Terminal
      * IDEs: IDLE, VS Code, PyCharm, Thonny (run main.py)
  - Hardware: any computer that can run Python 3. No special memory, disk,
    or graphics requirements (total size is under 50 KB).
  - No pip installs are needed.


6. CODING / NAMING CONVENTIONS
-------------------------------------------------------------------------------
The code follows PEP 8 (the standard Python style guide):

  - File names:       lowercase_with_underscores, chapter files are numbered
                      in play order, e.g. chapter1_docking_bay.py
  - Function names:   lowercase_with_underscores, e.g. play_chapter_1(),
                      ask_yes_no(), destroy_core()
  - Class names:      CapitalizedWords, e.g. Player
  - Variables:        lowercase_with_underscores, e.g. next_chapter,
                      has_data_chip
  - Constants:        UPPERCASE, e.g. GAME_TITLE, CHAPTERS,
                      Player.STARTING_AMMO
  - Indentation:      4 spaces, no tabs
  - Documentation:    every module, class, and function has a docstring
                      describing what it does, its parameters, and returns.
  - Chapter contract: every chapter file has one function named
                      play_chapter_N(player) that takes the Player object and
                      RETURNS the next chapter number, or None if the game
                      ended in that chapter.
  - Self-test:        every chapter file has an
                      if __name__ == "__main__": block so it can be run
                      by itself for testing.


7. HOW TO RUN / BUILD / DEPLOY
-------------------------------------------------------------------------------
BUILD: None needed. Python is interpreted, so there is no compile step.

RUN (see section 9 for the short version):
  1. Install Python 3.8+ from https://www.python.org/downloads/
     (Windows: tick "Add Python to PATH" during install.)
  2. Check it works:   python --version     (or python3 --version)
  3. Download or clone the project folder (section 2).
  4. Open a terminal in the project folder.
  5. Run:              python main.py       (or python3 main.py)

TEST A SINGLE CHAPTER: each chapter can be run alone, for example:
  python chapter3_hybrid_survivor.py
It creates a fresh Player, plays that chapter, and prints the result.

DEPLOY:
  - Push changes to GitHub:
        git add .
        git commit -m "Describe the change"
        git push
  - For the course submission, zip all .py files plus readme.txt into
    Eclipse9.zip. Do not include the __pycache__ folder.

TROUBLESHOOTING (for administrators)
  Problem: "python is not recognized" / "command not found"
    Fix:   Python is not installed or not on PATH. Reinstall with
           "Add Python to PATH", or use "python3" (macOS/Linux) or "py"
           (Windows).
  Problem: ModuleNotFoundError: No module named 'player' (or 'utils',
           'chapter1_docking_bay', ...)
    Fix:   All .py files must be in the SAME folder, and the game must be
           started from that folder. Check no file was renamed.
  Problem: SyntaxError on f-strings / print
    Fix:   You are running Python 2. Use Python 3.8+.
  Problem: Game repeats a question
    Fix:   Not an error. Input is validated, and the question is asked
           again until a listed answer is typed (e.g. yes/no).
  Problem: Need to quit mid-game
    Fix:   Press Ctrl+C. The game exits cleanly with a goodbye message.
  Problem: Old behaviour after editing code
    Fix:   Delete the __pycache__ folder and run again.


8. ARCHITECTURE OVERVIEW
-------------------------------------------------------------------------------
The game is split into small modules. main.py is the only entry point and
controls the flow; each chapter only handles its own story.

   main.py  (entry point / game loop)
     |
     |-- player.py      class Player: all game state
     |-- utils.py       ask_choice(), ask_yes_no(): input validation
     |
     |-- chapter1_docking_bay.py      play_chapter_1(player) -> 2
     |-- chapter2_crew_quarters.py    play_chapter_2(player) -> 3
     |-- chapter3_hybrid_survivor.py  play_chapter_3(player) -> 4
     |-- chapter4_core_chamber.py     play_chapter_4(player) -> 5, 3 or None
     |-- chapter5_aftermath.py        play_chapter_5(player) -> None

  Every chapter imports its input helpers from utils.py. main.py imports the
  Player class and all five chapter functions.

HOW THE GAME LOOP WORKS
  main.py keeps a dictionary CHAPTERS that maps a chapter number to its
  function. The loop is:

      next_chapter = 1
      while next_chapter is not None:
          next_chapter = CHAPTERS[next_chapter](player)

  Because each chapter returns where to go next, branching and looping are
  decided inside the chapters, and main.py never needs to change when the
  story changes. Returning None ends the game.

STORY FLOW AND BRANCHES
  Ch1 Docking Bay
     - Examine crates? yes -> supplies, log entry, +3 ammo
     - Access terminal? no -> door stays locked, LOOPS until yes
  Ch2 Crew Corridor
     - Hide or fight? fight wins only with 3+ ammo -> SECURITY BADGE
     - Read captain's logs? yes -> learns the name ELYSIA
  Ch3 Hybrid Survivor
     - Talk / attack / run. Talk -> may accept DATA CHIP
  Ch4 Core Chamber
     - Chip connected -> choose MERGE (go to Ch5) or DESTROY (Ending C)
     - No chip -> destroy now (Ending C) or LOOP back to Ch3
  Ch5 Aftermath
     - Check systems? (story only)
     - Earth (Ending A) or space (Ending B)

THE Player CLASS (player.py)
  Attributes:
    name               str    "Lieutenant Ava Kross"
    ammo               int    starts at 2; crates add 3; 3 needed to win
    inventory          list   e.g. ["supplies", "security badge"]
    has_data_chip      bool   set in Ch3
    elysia_awake       bool   set in Ch1 (controls the Ch1 loop)
    captains_logs_read bool   set in Ch2, changes Ch4 dialogue
    current_chapter    int    set at the start of every chapter
    ending             str    None until an ending is reached
  Class constants: STARTING_AMMO = 2, AMMO_NEEDED_TO_WIN = 3
  Methods:
    add_item(item), has_item(item), add_ammo(amount), can_win_fight(),
    show_status(), is_game_over()

FUNCTIONS BY FILE
  main.py
    show_intro()          prints title and story setup
    run_game()            creates a Player and runs the chapter loop
    main()                runs the game, offers replay, handles Ctrl+C
    Globals: GAME_TITLE (str), CHAPTERS (dict)
  utils.py
    ask_choice(prompt, options) -> str   repeats until a valid option
    ask_yes_no(prompt) -> bool           True for yes, False for no
  chapter1_docking_bay.py      play_chapter_1(player)
  chapter2_crew_quarters.py    play_chapter_2(player)
  chapter3_hybrid_survivor.py  play_chapter_3(player)
  chapter4_core_chamber.py     play_chapter_4(player), destroy_core(player)
  chapter5_aftermath.py        play_chapter_5(player)

  There are no global variables that change during play. All changing data
  lives on the single Player object, which is passed to each chapter as an
  argument.

ADDING A NEW CHAPTER (for new developers)
  1. Create chapter6_name.py with a function play_chapter_6(player) that
     returns the next chapter number or None.
  2. Import it in main.py and add 6: play_chapter_6 to CHAPTERS.
  3. Return 6 from whichever chapter should lead to it.
  4. If it needs new state, add an attribute in Player.__init__.


9. HOW TO START THE GAME
-------------------------------------------------------------------------------
  1. Open a terminal in the Eclipse9 folder.
  2. Type:   python main.py      (macOS/Linux: python3 main.py)
  3. Read the intro, then answer each prompt by typing one of the words in
     brackets, e.g. (yes/no) or (hide/fight), and pressing Enter.
     Answers are not case-sensitive.
  4. When an ending is reached, your final status is shown. Type "yes" to
     play again or "no" to quit.

  In IDLE / VS Code / PyCharm: open main.py and press Run (F5).

  Project files:
    main.py                      <- START HERE
    player.py
    utils.py
    chapter1_docking_bay.py
    chapter2_crew_quarters.py
    chapter3_hybrid_survivor.py
    chapter4_core_chamber.py
    chapter5_aftermath.py
    readme.txt


10. CHANGES SINCE MILESTONE 3
-------------------------------------------------------------------------------
  - Added the Player class (player.py) to replace the "state" dictionary.
  - Moved the duplicated ask_yes_no() into utils.py and added ask_choice().
  - Added main.py to import all chapters and run them in order.
  - Chapters now return the next chapter number instead of storing it.
  - Ch1: the terminal loop from the Milestone 2 flowchart is implemented.
  - Ch2: the fight result now depends on ammo (crates in Ch1 matter) instead
    of asking the player whether Ava won.
  - Ch3: added the "run" option from the Milestone 1 outline.
  - Ch4: the "hesitate" path now loops back to Ch3; the security badge and
    captain's logs now affect Ch4 text.
  - Added replay and clean exit on Ctrl+C.
===============================================================================
