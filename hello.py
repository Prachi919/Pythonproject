import time

questions = [
    {
        "question": "Which language is mainly used for AI?",
        "options": ["Java", "Python", "HTML", "CSS"],
        "answer": 2
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["func", "define", "def", "function"],
        "answer": 3
    },
    {
        "question": "What is the output of 5 + 3?",
        "options": ["6", "7", "8", "9"],
        "answer": 3
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["Integer", "Boolean", "String", "Float"],
        "answer": 2
    },
    {
        "question": "Which loop is used when the number of iterations is known?",
        "options": ["while", "for", "do-while", "if"],
        "answer": 2
    }
]

score = 0

print("=" * 50)
print("        PYTHON QUIZ APPLICATION")
print("=" * 50)

name = input("Enter your name: ")

print("\nRules:")
print("1. Each correct answer = 1 mark")
print("2. You have 15 seconds for each question")
input("\nPress Enter to Start...")

for i in range(len(questions)):
    q = questions[i]

    print("\n" + "-" * 50)
    print("Question", i + 1)
    print(q["question"])

    for j in range(4):
        print(j + 1, ".", q["options"][j])

    start = time.time()

    try:
        answer = int(input("Enter your answer (1-4): "))
    except ValueError:
        answer = 0

    end = time.time()

    if end - start > 15:
        print("Time Over!")
        continue

    if answer == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")
        print("Correct Answer:", q["options"][q["answer"] - 1])

percentage = (score / len(questions)) * 100

print("\n" + "=" * 50)
print("             QUIZ RESULT")
print("=" * 50)

print("Name              :", name)
print("Total Questions   :", len(questions))
print("Correct Answers   :", score)
print("Wrong Answers     :", len(questions) - score)
print("Percentage        :", round(percentage, 2), "%")

if percentage >= 50:
    print("Result            : PASS")
else:
    print("Result            : FAIL")

print("=" * 50)
print("Thank you for playing!")