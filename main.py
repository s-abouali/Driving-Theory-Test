print("🚗 DRIVING THEORY TEST 🚗")
print("=" * 40)
print("Answer each question with A, B, C, or D.")
print("You need at least 7/10 to pass.\n")

questions = [
    {
        "question": "What should you do when approaching a red traffic light?",
        "options": ["A. Speed up", "B. Stop", "C. Continue if no cars are coming", "D. Honk"],
        "answer": "B"
    },
    {
        "question": "What does a triangular road sign usually indicate?",
        "options": ["A. Warning", "B. Parking", "C. One-way road", "D. Speed limit"],
        "answer": "A"
    },
    {
        "question": "What should you do before changing lanes?",
        "options": ["A. Accelerate immediately", "B. Check mirrors and blind spots", "C. Turn off your lights", "D. Honk continuously"],
        "answer": "B"
    },
    {
        "question": "What is the safest action if you feel very tired while driving?",
        "options": ["A. Open the window", "B. Turn the music louder", "C. Stop and rest", "D. Drive faster"],
        "answer": "C"
    },
    {
        "question": "What does a STOP sign require you to do?",
        "options": ["A. Slow down", "B. Stop completely", "C. Flash your headlights", "D. Yield only if necessary"],
        "answer": "B"
    },
    {
        "question": "Why is wearing a seat belt important?",
        "options": ["A. It saves fuel", "B. It improves visibility", "C. It reduces the risk of serious injury", "D. It makes the car faster"],
        "answer": "C"
    },
    {
        "question": "What should you do when an emergency vehicle approaches with sirens?",
        "options": ["A. Block its path", "B. Give way safely", "C. Race it", "D. Ignore it"],
        "answer": "B"
    },
    {
        "question": "What is a blind spot?",
        "options": ["A. An area you cannot see directly or in your mirrors",
                    "B. A broken headlight",
                    "C. A dirty windshield",
                    "D. A dark road"],
        "answer": "A"
    },
    {
        "question": "What should you do when driving in heavy rain?",
        "options": ["A. Increase your speed", "B. Reduce speed and increase distance",
                    "C. Turn off headlights", "D. Follow the car in front closely"],
        "answer": "B"
    },
    {
        "question": "What is the purpose of a speed limit?",
        "options": ["A. To make traffic slower for no reason",
                    "B. To improve road safety",
                    "C. To save car batteries",
                    "D. To prevent overtaking"],
        "answer": "B"
    }
]

score = 0

for number, question in enumerate(questions, 1):
    print(f"\nQuestion {number}: {question['question']}")

    for option in question["options"]:
        print(option)

    while True:
        answer = input("Your answer: ").strip().upper()

        if answer in ["A", "B", "C", "D"]:
            break

        print("Please enter A, B, C, or D.")

    if answer == question["answer"]:
        print("✅ Correct!")
        score += 1
    else:
        print(f"❌ Incorrect! The correct answer was {question['answer']}.")

print("\n" + "=" * 40)
print("🏁 TEST COMPLETE")
print("=" * 40)

percentage = (score / len(questions)) * 100

print(f"Score: {score}/{len(questions)}")
print(f"Percentage: {percentage:.0f}%")

if score >= 7:
    print("🎉 Congratulations! You PASSED the driving theory test!")
else:
    print("❌ You FAILED the test.")
    print("Keep studying the rules of the road and try again!")
