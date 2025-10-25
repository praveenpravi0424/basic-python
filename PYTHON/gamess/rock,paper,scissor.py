#algotrithm :
# User winning scenarios

#   1. user=rock and com=scissor
#   2. user=paper and com = rock
#   3. user = scissor and com = paper
#   4. user == com say "TIE"

#generate a random choices 

import random

while True:

 choices = ['rock','paper','scissor']

computerChoice = random.choice(choices) 

print(computerChoice)

userChoice = input("Enter Choice 1.rock 2.paper  3.scissor: ")

if(userChoice==computerChoice):
   print("its TIE")

elif(userChoice =='paper' and computerChoice=='rock' or userChoice=='scissor' and computerChoice =='paper' or userChoice=='rock' and computerChoice =='scissor'):
    print("You Won 🎉")

else:
    print("Computer Wins")

    play_again = input("\ndo you want to play again? (yes/no):").strip().lower()
    if play_again !='yes':
                print("thanks for playing")

#run the game 
play_again 