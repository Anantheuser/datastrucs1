import random

numbers = [5, 12, 23, 34, 45, 56, 67, 78, 89]
judge_choice = random.choice(numbers)
guess = int(input("Guess the number chosen by the judge: "))

if guess > judge_choice:
    print("Too high! Try a smaller number.")
elif guess < judge_choice:
    print("Too low! Try a larger number.")
else:
    print("Congratulations! You guessed it right.")
