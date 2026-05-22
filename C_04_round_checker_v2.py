import random


# Checks user enters a valid option based on a list
def string_checker(question, valid_ans=('yes', 'no')):
    error = f"Please enter a valid option from the following list: {valid_ans}"
    while True:
        user_response = input(question).lower()
        for item in valid_ans:
            if item == user_response or user_response == item[0]:
                return item
        print(error)
        print()


# Display instructions
def instructions():
    print('''
*** Instruction ***
  To begin, choose the number of rounds (or press <enter> for
  infinite mode).
  Then play a normal math quiz and answer them correctly.

  Our goal is to make your mind do math quickly without a calculator.
  This is an example of how you will play, (10 * 1 = 10) (20/2 = 10)
  (13 + 4 = 17) (18 - 9 = 9)

  Press <xxx> to end the game at anytime.

  Good Luck! 
    ''')


# Check for valid integer or infinite mode
def int_check(question):
    while True:
        error = "Please enter an integer that is 1 or more."
        to_check = input(question)
        if to_check == "":
            return "infinite"
        try:
            response = int(to_check)
            if response < 1:
                print(error)
            else:
                return response
        except ValueError:
            print(error)

# Main routine Start here
print()
print("✖️➕➖➗ Math Quiz Game ✖️➕➖➗")
print()

want_instructions = string_checker("Do you want to read the instructions? ")
if want_instructions == "yes":
    instructions()

# Check for valid integer or infinite mode
def int_check(question):
    while True:
        error = "Please enter an integer that is 1 or more."
        to_check = input(question)
        if to_check == "":
            return "infinite"
        try:
            response = int(to_check)
            if response < 1:
                print(error)
            else:
                return response
        except ValueError:
            print(error)

# Initialise game variables
mode = "regular"
rounds_played = 0

# Ask user for number of rounds / infinite mode
num_rounds = int_check("Rounds <enter for infinite mode>: ")

# Check for the string "infinite" returned by int_check
if num_rounds == "infinite":
    mode = "infinite"
    print("You chose infinite mode!")
    num_rounds = 1  # Set a baseline value to allow the loop to start

# Game loop starts here
while mode == "infinite" or rounds_played < num_rounds:
    print(f"\nRound {rounds_played + 1} ")
    user_choice = input("Enter answer: ")

    if user_choice == "xxx":
        print("Thanks for playing!")
        break

    # Placeholder for game logic
    print(f"You typed: {user_choice}")

    rounds_played += 1
