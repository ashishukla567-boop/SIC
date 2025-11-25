#number guessing game 
from art import logo
print(logo)
import art #every thing in this file gets imported from art.py
from random import randint
easy_level_attempts=10
hard_level_attempts=5
def check_aanswer(guess,answer,attempts):
    if guess>answer:
        print("too high")
        return attempts-1
    elif guess<answer:
        print("too low")
        return attempts-1
    else:
        print("your answer is correct ! you win !")
def set_difficulty():
    level=input("choose a difficulty. type 'easy' or 'hard':")
    if level.lower()=='easy':
        return easy_level_attempts
    else:
        return hard_level_attempts
def game():
    print("welcome to the number guessing game !")
    print("i am thinking of a number between 1 and 100")
    answer=randint(1,100)
    no_of_turns=set_difficulty()
    guess=0
    while guess!=answer:
        print(f"you have {no_of_turns} attempts remaining to guess of number")
        guess=int(input("make a guess:"))
        no_of_turns=check_aanswer(guess,answer,no_of_turns)
        if no_of_turns==0:
            print(f"you lost the game ! correct number was {answer}")
            return
        elif guess!=answer:
            print("guess again")
game()


