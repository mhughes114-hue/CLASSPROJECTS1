# Program: Even or Odd Number Checker
# Description: Loops through a list of 15 numbers and prints whether each is even or odd.

# Variable Documentation:
# numbers (list of int): Stores a collection of 15 whole numbers to evaluate.
# number (int): Loop control variable representing the current number from the list.

# Create a list of 15 numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]

# Loop through each number in the list
for number in numbers:
    # Check if the number is evenly divisible by 2
    if (number % 2 == 0):
        print(str(number) + " is even")
    else:
        print(str(number) + " is odd")
