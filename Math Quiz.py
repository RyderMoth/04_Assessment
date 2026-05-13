import random
import math


# checks user enter yes (y) or (no)
# Check that users have entered a valid
# option based on a list
def string_checker(question, valid_ans=('yes', 'no')):
    error = f"Please enter a valid option from the following list: {valid_ans}"

    while True:

        # Get user response and make sure it's lowercase
        user_response = input(question).lower()

        for item in valid_ans:
            # check if the user response is a word in the list
            if item == user_response:
                return item

            # check if the user response is the same as
            # the first letter of an item in the list
            elif user_response == item[0]:
                return item

        # print error if user does not enter something that is valid
        print(error)
        print()


# Display instructions
def instructions():
    print('''

*** Instruction ***

  To begin, choose the number of rounds (or press <enter> for
  infinite mode).

  Then play a normal math quiz and answer them correctly. Use 
  calculator if you don't know the answer.

  Our goal is to make your mind do math quickly, and for your 
  goal, you need to answer each of them correctly without a 
  calculator.

Press <xxx> to end the game at anytime.

Good Luck! 

    ''')


# Main routine
print()
print("✖️➕➖➗ Math Quiz Game ✖️➕➖➗")
print()

# ask user if they want instructions and display
# them if requested
want_instructions = string_checker("Do you want to read the instructions? ")

# checks users enter yes (y) or no (n)
if want_instructions == "yes":
    instructions()

def int_check(question):
    while True:
        error= "Please enter an integer that is 1 or more."

        to_check = input(question)

        # check for infinite mode
        if to_check == "":
            return "infinite"

        try:
            response = int(to_check)

            # checks that the number is more than / equal to 1
            if response < 1:
                print(error)
            else:
                return response

        except ValueError:
            print(error)

# Main Routine Starts here

# Intialise game variables
mode = "regular"
rounds_played = ""

# Instruction

# Ask user for number of rounds / infinite mode
num_rounds = int_check("Rounds <enter for infinite mode>: ")

if num_rounds == "":
    mode = "infinite"
    print("you chose infinite")
    num_rounds = 5

# Game loop starts here
while rounds_played < num_rounds:
    user_choice = input("choose: ")

    if user_choice == "xxx":
        break

    # if user are in infinite mode, increase the number of rounds!
    if mode == "infinite":
        num_rounds += 1