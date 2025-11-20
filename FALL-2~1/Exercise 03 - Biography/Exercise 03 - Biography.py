## Exercise 3: Biography - 25 Marks
#
#In this exercise, you'll create a program that stores and prints your name, hometown, and age to the console using a Python dictionary.
#
#### Steps:
##1. Store the information (name, hometown, and age) as key-value pairs in a dictionary.
#2. Print the values on separate lines using a single `print()` statement.
#3. Use variables with appropriate data types for each piece of information.
#
#
#
#### Advanced Requirements:
#Have the user input their name, hometown, and age instead of hardcoding the values.
#Try giving both your first and second name when asked for your name. What happens? How can you handle multiple words in Python?
#Test the program by entering a string value for age (e.g., "twenty"). What happens? How can you prevent this issue?

#Biography system
biography = {
    "first_name": input("Enter your first name: "),
    "middle_name": input("Enter your middle name (or press Enter to skip): "),
    "last_name": input("Enter your last name: "),
    "hometown": input("Enter your hometown: "),
    "age": None
}
# Solution to handle age input and validations

while biography["age"] is None:
    try:
        age_input = input("Enter your age: ").strip()
        if age_input.isdigit():
            biography["age"] = int(age_input)
        else:
            print("Please enter a valid number for age.")
    except ValueError:
        print("Please enter a valid number for age.")

print(f"Name: {biography['first_name']} {biography['last_name']}\nHometown: {biography['hometown']}\nAge: {biography['age']}")

