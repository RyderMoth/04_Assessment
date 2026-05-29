import random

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