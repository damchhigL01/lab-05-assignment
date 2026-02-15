"""
Program Name: Dice Rolling Terms Game
Author: Damchhig Lama
Purpose: This program rolls two dice and prints the special term 
based on the dice values. The game continues until the user decides to quit.
Starter Code: No starter code was used.
Date: 02/14/2026
"""

import random


def get_roll_term(die1: int, die2: int) -> str:
    """
    This function checks the dice values and returns
    the correct term based on the assignment table.
    """

    total: int = die1 + die2

    if die1 == 1 and die2 == 1:
        return "Snake Eyes"

    elif (die1 == 1 and die2 == 2) or (die1 == 2 and die2 == 1):
        return "Ace Caught a Deuce"

    elif die1 == 2 and die2 == 2:
        return "Little Joe from Kokomo"

    elif (die1 == 1 and die2 == 4) or (die1 == 4 and die2 == 1):
        return "Little Phoebe"

    elif (die1 == 2 and die2 == 3) or (die1 == 3 and die2 == 2):
        return "Little Phoebe"

    elif die1 == 3 and die2 == 3:
        return "Jimmy Hicks from the Sticks"

    elif (die1 == 6 and die2 == 1) or (die1 == 1 and die2 == 6):
        return "Six Ace"

    elif die1 == 4 and die2 == 4:
        return "Eighter from Decatur"

    elif (die1 == 3 and die2 == 6) or (die1 == 6 and die2 == 3):
        return "Nina from Pasadena"

    elif (die1 == 4 and die2 == 5) or (die1 == 5 and die2 == 4):
        return "Nina from Pasadena"

    elif die1 == 5 and die2 == 5:
        return "Puppy Paws"

    elif (die1 == 6 and die2 == 5) or (die1 == 5 and die2 == 6):
        return "Six Five no Jive"

    elif die1 == 6 and die2 == 6:
        return "Boxcars"

    else:
        return f"No special term for total {total}"


def main() -> None:
    """
    This function runs the dice rolling game.
    It keeps rolling until the user chooses to quit.
    """

    print("Welcome to the Dice Rolling Game!")

    while True:
        die1: int = random.randint(1, 6)
        die2: int = random.randint(1, 6)
        total: int = die1 + die2

        print("\nYou rolled:")
        print("Die 1:", die1)
        print("Die 2:", die2)
        print("Total:", total)

        term: str = get_roll_term(die1, die2)
        print("Term:", term)

        choice: str = input("\nRoll again? (y/n): ").lower()

        if choice != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
