import random

rock ='''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

user_input = int(input("What do you choose? Type 0 for Rock, 1 for Paper and 2 for Scissors\n"))
comp_chooses = random.randint(0,2)

if user_input == 0:
    print(rock)
    if comp_chooses == 0:
        print("Computer chose:")
        print(rock)
        print("It's a draw")
    elif comp_chooses == 1:
        print("Computer chose:")
        print(paper)
        print("You lose")
    elif comp_chooses == 2:
        print("Computer chose:")
        print(scissors)
        print("You won!")
elif user_input == 1:
    print(paper)
    if comp_chooses == 0:
        print("Computer chose:")
        print(rock)
        print("You won!")
    elif comp_chooses == 1:
        print("Computer chose:")
        print(paper)
        print("It's a draw")
    elif comp_chooses == 2:
        print("Computer chose:")
        print(scissors)
        print("You lost")
elif user_input == 2:
    print(scissors)
    if comp_chooses == 0:
        print("Computer chose:")
        print(rock)
        print("You lost")
    elif comp_chooses == 1:
        print("Computer chose:")
        print(paper)
        print("You won!")
    elif comp_chooses == 2:
        print("Computer chose:")
        print(scissors)
        print("It's a draw")
else:
    print("You didn't enter a valid value")
