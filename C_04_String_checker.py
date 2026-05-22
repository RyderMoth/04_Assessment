import random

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
        # Round division to 1 decimal place for simplicity
        ans = round(num1 / num2, 1)

    question_text = (f"What is {num1} {op} {num2}?"
                     f" = ")
    return question_text, ans