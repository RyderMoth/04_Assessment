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

Examples:
(10 * 1 = 10)
(20 / 2 = 10)
(13 + 4 = 17)
(18 - 9 = 9)

If division answer gets decimal round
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


# Generates a random math problem
def generate_question():

    operations = ['+', '-', '*', '/']
    op = random.choice(operations)

    if op in ['*', '/']:
        num2 = random.randint(1, 10)

        if op == '/':
            ans = random.randint(1, 10)
            num1 = num2 * ans

        else:
            num1 = random.randint(1, 10)
            ans = num1 * num2

    else:
        num1 = random.randint(1, 20)
        num2 = random.randint(1, 20)

        if op == '+':
            ans = num1 + num2

        else:
            ans = num1 - num2

    question_text = f"What is {num1} {op} {num2}? = "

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
game_history = []

# Ask user for number of rounds / infinite mode
num_rounds = int_check("Rounds <enter for infinite mode>: ")

# Check for infinite mode
if num_rounds == "infinite":
    mode = "infinite"
    print("♾️ You chose infinite mode! ♾️")

# Game loop
while mode == "infinite" or rounds_played < num_rounds:
    print(f"\n Round {rounds_played + 1}")

    # Generate question
    quiz_question, correct_answer = generate_question()

    user_choice = input(quiz_question).lower()

    # Exit code
    if user_choice in ["x", "xxx"]:
        break

    try:
        user_ans = float(user_choice)

        if user_ans == correct_answer:
            print("✅ Correct! ✅")
            score += 1
            game_history.append(
                f"Round {rounds_played + 1}: "
                f"{quiz_question}{user_ans} | Correct ✅"
            )

        else:
            print(f"❌ Incorrect! The correct answer was {correct_answer}")
            game_history.append(
                f"Round {rounds_played + 1}: "
                f"{quiz_question}{user_ans} | "
                f"Incorrect ❌ (Correct: {correct_answer})"
            )

    except ValueError:
        print(f"🚫 Invalid input. The correct answer was {correct_answer}")

        game_history.append(
            f"Round {rounds_played + 1}: "
            f"{quiz_question}'{user_choice}' | "
            f"Invalid Input 🚫 (Correct: {correct_answer})"
        )

    rounds_played += 1


# Game Over Summary
print("\n💣💣💣 Game Over 💣💣💣")

print(f"You played {rounds_played} round(s).")
print(f"Your final score: {score}/{rounds_played}")

# Ask if they want history
see_history = string_checker(
    "\nDo you want to see your game history? ")

if see_history == "yes":

    print("\n📜 Game History 📜")

    for item in game_history:
        print(item)

print("\n👍 Thanks For Playing 👍")