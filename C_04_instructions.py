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

print("program continues")
