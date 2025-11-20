### Exercise 10: Is it even? - 35 Marks
#
#Write a program that tests if a value is even or odd. Follow the instructions outlined below:
#
#### Instructions:
#* The program should ask the user for a number from within the main function.
#* The entered number should be passed to a function that determines if the value is even or odd.
#* The function should return a message indicating whether the number is even or odd.
#* The message returned by the function should be printed from within the main function.
#


#Solution:
def main():
    number = int(input("Enter a number: "))  # Ask the user for a number
    result = is_even_or_odd(number)  # Pass the number to the function
    print(result)  # Print the message returned by the function
def is_even_or_odd(num):
    if num % 2 == 0:
        return f"The number {num} is even."  # Return message for even number
    else:
        return f"The number {num} is odd."  # Return message for odd number

main()



