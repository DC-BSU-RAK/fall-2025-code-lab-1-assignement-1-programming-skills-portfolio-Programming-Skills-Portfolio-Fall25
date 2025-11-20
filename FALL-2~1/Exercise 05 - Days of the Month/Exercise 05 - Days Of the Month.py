### Exercise 5: Days of the Month - 30 Marks
#
#Write a program that tells a user how many days there are in a specific month. Use a dictionary to map the month numbers (1-12) to the number of days in each month.
#
#### Instructions:
#1. Create a Dictionary: Define a dictionary where the keys are month numbers and the values are the number of days in those months.
#2. Input Handling: Ask the user to input the month number.
#3. Check and Output: Use an if-else statement to check if the input is valid and print the number of days in the corresponding month.
#
#### Advanced Requirement:
#Leap Year Adjustment: Modify the program to account for leap years. For February, ask the user if the year is a leap year and adjust the number of days accordingly.

# Define a dictionary mapping month numbers to number of days
month_days = {
    1: 31, # January
    2: 28, # February (default, will adjust for leap years)
    3: 31, # March
    4: 30, # April
    5: 31, # May
    6: 30, # June
    7: 31, # July
    8: 31, # August
    9: 30, # September
    10: 31, # October
    11: 30, # November
    12: 31  # December
}

month_names = {
    1: "January",
    2: "February",
    3: "March",
    4: "April",
    5: "May",
    6: "June",
    7: "July",
    8: "August",
    9: "September",
    10: "October",
    11: "November",
    12: "December"
}

# Get user input for month number
while True:
    month = int(input("Enter the month number (1 - january, 2 - February, ..., 12 - December): "))
    if month in month_days:
        # Check for February to handle leap year
        if month == 2:
            required_responses = ['yes', 'no']
            while True:
                leap_year = input("Is it a leap year? (yes/no): ").strip().lower()
                if leap_year == 'yes':
                    print("February has 29 days.")
                    break
                elif leap_year == 'no':
                    print("February has 28 days.")
                    break
                else:
                    print("Please answer 'yes' or 'no'.")
        else:
            print(f"The month of {month_names[month]} has {month_days[month]} days.")
        break
    else:
        print("Invalid month number. Please enter a number between 1 and 12.")
