# Exercise 0: Example
#
# This is a practice exercise to help you understand how to write code "inside" a provided Python function.
#
# We'll create a function that checks a condition and prints a specific greeting message based on that condition.
#
# Requirements:
# - The function is named `print_greeting`.
# - Inside the function, declare a variable `python_is_fun` and set it to `True`.
# - Use a conditional statement to check if `python_is_fun` is `True`.
# - If `python_is_fun` is `True`, print the message "Python is fun!"

def print_greeting():
    # Your code goes here. Remember to indent!
    python_is_fun = True
    if python_is_fun:
        print("Python is fun!")

# Call the function
print_greeting()



# Exercise 1: Vowel or Consonant
#
# Write a Python function named `check_letter` that determines if a given letter
# is a vowel or a consonant.
#
# Requirements:
# - The function should prompt the user to enter a letter (a-z or A-Z) and determine its type.
# - It should handle both uppercase and lowercase letters.
# - If the letter is a vowel (a, e, i, o, u), print: "The letter x is a vowel."
# - If the letter is a consonant, print: "The letter x is a consonant."
# - Replace 'x' with the actual letter entered by the user.
#
# Hints:
# - Use the `input()` function to capture user input.
# - Utilize the `in` operator to check for vowels.
# - Ensure to provide feedback for non-alphabetical or invalid entries.

def check_letter():
    user_letters = input('enter a letter here :').lower()
    if user_letters == 'a':
        print(f'the letter {user_letters} is a vowl')
    elif user_letters == 'e':
        print(f'the letter {user_letters} is a vowl')
    elif user_letters == 'i':
        print(f'the letter {user_letters} is a vowl')
    elif user_letters == 'o':
        print(f'the letter {user_letters} is a vowl')
    elif user_letters == 'u':
        print(f'the letter {user_letters} is a vowl')
    elif user_letters == 'w' or user_letters == 'q' or user_letters == 'r' or user_letters == 't' or user_letters == 'y' or user_letters == 'p' or user_letters == 's' or user_letters == 'd' or user_letters == 'f' or user_letters == 'g' or user_letters == 'h' or user_letters == 'j' or user_letters == 'k' or user_letters == 'b' or user_letters == 'v' or user_letters == 'c' or user_letters == 'x' or user_letters == 'z' or user_letters == 'l' or user_letters == 'n' or user_letters == 'm' :
        print(f'the letter {user_letters} is a consonant')
    else :
        print('invalid')


# Call the function
check_letter()


# Exercise 2: Old enough to vote?
#
# Write a Python function named `check_voting_eligibility` that determines if a user is old enough to vote.
# Fill in the logic to perform the eligibility check inside the function.
#
# Function Details:
# - Prompt the user to input their age: "Please enter your age: "
# - Validate the input to ensure the age is a possible value (no negative numbers).
# - Determine if the user is eligible to vote. Set a variable for the voting age.
# - Print a message indicating whether the user is eligible to vote based on the entered age.
#
# Hints:
# - Use the `input()` function to capture the user's age.
# - Use `int()` to convert the input to an integer. Ensure to handle any conversion errors gracefully.
# - Use a conditional statement to check if the age meets the minimum voting age requirement.

def check_voting_eligibility():
    user_age = int(input('enter your age :'))
    if user_age <= 0 :
        print('invalid')
    elif user_age > 18 :
        print('go vote!')
    elif user_age < 18 : 
        print('not old enough to vote!')
    else:
        print('invalid')

# Call the function
check_voting_eligibility()


# Exercise 3: Calculate Dog Years
#
# Write a Python function named `calculate_dog_years` that calculates a dog's age in dog years.
# Fill in the logic to perform the calculation inside the function.
#
# Function Details:
# - Prompt the user to enter a dog's age: "Input a dog's age: "
# - Calculate the dog's age in dog years:
#      - The first two years of the dog's life count as 10 dog years each.
#      - Each subsequent year counts as 7 dog years.
# - Print the calculated age: "The dog's age in dog years is xx."
# - Replace 'xx' with the calculated dog years.
#
# Hints:
# - Use the `input()` function to capture user input.
# - Convert the string input to an integer using `int()`.
# - Apply conditional logic to perform the correct age calculation based on the dog's age.

def calculate_dog_years():
    dog_age = int(input('enter your dog age :'))
    if dog_age <= 0 :
        print('invalid')
    elif dog_age < 3 :
        print(f'your dog age is {dog_age * 10}')
    elif dog_age > 2 : 
        print(f'your dog age is {((dog_age - 2) * 7) + 20} ')
    else:
            print('invalid')
    # Your control flow logic goes here

# Call the function
calculate_dog_years()




# Exercise 4: Weather Advice
#
# Write a Python script named `weather_advice` that provides clothing advice based on weather conditions.
#
# Requirements:
# - The script should prompt the user to enter if it is cold (yes/no).
# - Then, ask if it is raining (yes/no).
# - Use logical operators to determine clothing advice:
#   - If it is cold AND raining, print "Wear a waterproof coat."
#   - If it is cold BUT NOT raining, print "Wear a warm coat."
#   - If it is NOT cold but raining, print "Carry an umbrella."
#   - If it is NOT cold AND NOT raining, print "Wear light clothing."
#
# Hints:
# - Use logical operators (`AND`, `OR`, `NOT`) in your if statements to handle multiple conditions.

def weather_advice():
    cold = input('is it cold or not ? (yes/no) : ').lower()
    raining = input('is it raining or not ? (yes/no) : ').lower()
    if cold == 'yes' and raining == 'yes':
        print('Wear a waterproof coat.')
    elif cold == 'yes' and raining == 'no':
        print('Wear a warm coat.')
    elif cold == 'no' and raining == 'yes' :
        print('carry an umbrella')
    elif cold == 'no' and raining == 'no' :
        print('Wear light clothing.')
# Call the function
weather_advice()
