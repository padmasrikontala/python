questions = [
    ("What is 2 + 2?", "4"),
    ("What is the capital of France?", "paris"),
    ("How many days are in a week?", "7"),
    ("What color do you get by mixing red and white?", "pink"),
    ("What is 5 * 3?", "15"),
    ("Which planet is known as the Red Planet?", "mars"),
    ("How many sides does a triangle have?", "3"),
    ("What is the opposite of hot?", "cold"),
    ("What is the first month of the year?", "january"),
    ("How many hours are in a day?", "24")
]

score = 0

for number, (question, correct_answer) in enumerate(questions, start=1):
    answer = input(f"{number}. {question} ").strip().lower()

    if answer == correct_answer:
        print("Correct!")
        score += 1
    else:
        print(f"Incorrect. The answer is {correct_answer}.")

print(f"\nFinal score: {score}/{len(questions)}")