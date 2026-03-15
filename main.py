from art import logo
print(logo)
import random
ref_num = random.randint(1,100)

def too_high(num):
    if num > ref_num:
        print("Too high")

def too_low(num):
    if  ref_num > num:
        print("Too low")

def equal(num):
    if num == ref_num:
        print("You guessed the number.YOU WON!")

print("Welcome to the Number Guessing Game!\nI'm thinking of a number between 1 and 100.")
level = input("Choose a difficulty. Type 'easy' or 'hard':").lower()
n = 0
if level == 'hard':
    for i in range(1,6):
        n += 1
        print(f"You have {6-i} attempts remaining to guess the number.")
        guessed = int(input("Make a guess:"))
        if guessed > ref_num:
            num = guessed
            too_high(num)

        elif guessed < ref_num:
            num = guessed
            too_low(num)

        else:
            num = guessed
            equal(num)
            break

    if n ==5:
        print("You've run out of guesses. Refresh the page to run again.")

elif level == 'easy':
    for i in range(1,11):
        n += 1
        print(f"You have {11-i} attempts remaining to guess the number.")
        guessed = int(input("Make a guess:"))
        if guessed > ref_num:
            num = guessed
            too_high(num)

        elif guessed < ref_num:
            num = guessed
            too_low(num)

        else:
            num = guessed
            equal(num)
            break
    if n ==10:
        print("You've run out of guesses. Refresh the page to run again.")

