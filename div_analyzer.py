# 1. Ask the user for a number
user_input = input("Enter a number to test the machine: ")

# 2. Convert the text input into a whole number (integer)
number = int(user_input)

# 3. The "0 Leftover" Test
if number % 2 == 0:
    print(f"Machine says: 0 leftover. {number} is EVEN!")
else:
    print(f"Machine says: 1 leftover. {number} is ODD!")
