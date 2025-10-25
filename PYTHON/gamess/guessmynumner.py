# 1. generate a Random number b/w 1-20
# 2. user has to guess the SN 
# 3. UG === SN say "Correct Guess"
# 4. UG > SN say "Too High"
# 5. UG < SN say "Too Low"

import random
 
secrentNumber = random.randint(1,20)
score=20

while True:
        userGuess = int(input("Enter a Guess 🤔 : ")) 
             

        if(userGuess==secrentNumber):
            print("Correct guess ")
            print(f"your score:{score}/20")
            break

        elif(userGuess > secrentNumber):
            print("Too High📈")

        else:
            print("Too Low 📉")
            score-=1 
            