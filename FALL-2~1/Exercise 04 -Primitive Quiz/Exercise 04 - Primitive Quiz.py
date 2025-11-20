### Exercise 4: Primitive Quiz - 30 Marks
#
#In this exercise, you'll create a simple program that asks the user a question, evaluates their answer, and provides feedback.
#
#### Steps:
#1. Write a program that asks the user "What is the capital of France?" and waits for their response.
#2. If the user's answer is correct (i.e., "Paris"), the program should print a message saying the answer is correct.
#3. If the answer is incorrect, the program should print a message saying the answer is wrong.
#
#### Advanced Requirements:
#Ignore Capitalization: Modify your program to accept answers regardless of the capitalization (e.g., "paris", "Paris", and "PaRis" should all be considered correct).
#Multiple Questions: Extend the program into a quiz that asks for the capitals of 10 European countries. Provide feedback for each question.


#This is the section for my code

print("Welcome to the European Capitals Quiz!")
break
print("You will be asked 10 questions about the capitals of European countries.")
score = 0
print("Let's begin!\n")
print("1. What is the capital of France?")
answer1 = input("Your answer: ") .strip().lower()
if answer1 == "paris":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Paris.\n")
print("2. What is the capital of Germany?")
answer2 = input("Your answer: ") .strip().lower()
if answer2 == "berlin":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Berlin.\n")
print("3. What is the capital of Italy?")
answer3 = input("Your answer: ") .strip().lower()
if answer3 == "rome":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Rome.\n")
print("4. What is the capital of Spain?")
answer4 = input("Your answer: ") .strip().lower()
if answer4 == "madrid":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Madrid.\n")
print("5. What is the capital of Portugal?")
answer5 = input("Your answer: ") .strip().lower()
if answer5 == "lisbon":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Lisbon.\n")
print("6. What is the capital of Greece?")
answer6 = input("Your answer: ") .strip().lower()
if answer6 == "athens":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Athens.\n")
print("7. What is the capital of Netherlands?")
answer7 = input("Your answer: ") .strip().lower()
if answer7 == "amsterdam":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Amsterdam.\n")
print("8. What is the capital of Belgium?")
answer8 = input("Your answer: ") .strip().lower()
if answer8 == "brussels":   
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Brussels.\n")
print("9. What is the capital of Austria?")
answer9 = input("Your answer: ") .strip().lower()
if answer9 == "vienna":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Vienna.\n") 
print("10. What is the capital of Switzerland?")
answer10 = input("Your answer: ") .strip().lower()
if answer10 == "bern":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Bern.\n")
print(f"Quiz Over! Your total score is {score} out of 10.")
if score >= 8:
    print("Excellent work!")
elif score >= 5:
    print("Good job!")
elif score >= 3:
    print("You can do better!")
else:
    print("Better luck next time!")
print("Thank you for playing the European Capitals Quiz!")