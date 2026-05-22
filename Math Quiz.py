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
  (13 + 4 = 17) (18 - 9 = 9). If division answer gets decimal round
  it to 1 decimal place for the correct answer.
  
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

# Generates a random math problem and returns (question_text, correct_answer)
def generate_question():
    operations = ['+', '-', '*', '/']
    op = random.choice(operations)

    # Keep small number 1-10 for multiplication / division, slightly larger for addition / subtraction
    if op in ['*', '/']:
        num1 = random.randint(1, 10)
        num2 = random.randint(1, 10)
    else:
        num1 = random.randint(1, 20)
        num2 = random.randint(1, 20)

    if op == '+':
        ans = num1 + num2
    elif op == '-':
        ans = num1 - num2
    elif op == '*':
        ans = num1 * num2
    elif op == '/':
        # Round division to 1 decimal place for simplicity if answer include decimal
        ans = round(num1 / num2, 1)

    question_text = (f"What is {num1} {op} {num2}?"
                     f" = ")
    return question_text, ans



# Main Routine Starts here
print()
print("✖️➕➖➗ Math Quiz Game ✖️➕➖➗")
print()

want_instructions = string_checker("Do you want to read the instructions? ")
if want_instructions == "yes":
    instructions()

# Initialise game variables
mode = "regular"
rounds_played = 0
score = 0

# Ask user for number of rounds / infinite mode
num_rounds = int_check("Rounds <enter for infinite mode>: ")

# Check for the string "infinite"
if num_rounds == "infinite":
    mode = "infinite"
    print("♾️You chose infinite mode!♾️")
    num_rounds = 1  # Set a baseline value to allow the loop to start

# Game loop starts here
while mode == "infinite" or rounds_played < num_rounds:
    print(f"\n Round {rounds_played + 1} ")

    # Random question and its answer
    quiz_question, correct_answer = generate_question()

    user_choice = input(quiz_question).lower()

    if user_choice == "x":
        break

    if user_choice == "xxx":
        break

    try:
        # Convert user input to float to handle decimals in division
        user_ans = float(user_choice)

        if user_ans == correct_answer:
            print("✅Correct!✅ ")
            score += 1
        else:
            print(f"❌Incorrect!❌. The correct answer was {correct_answer}")

    except ValueError:
        print(f"🚫Invalid input🚫. The correct answer was {correct_answer}")

    rounds_played += 1

# Game Over Summary / history
print("\n💣💣💣Game Over💣💣💣")
print(f"You played {rounds_played} round(s).")
print(f"Your final score: {score}/{rounds_played}")
print()
print(f"👍Thanks For Playing👍")