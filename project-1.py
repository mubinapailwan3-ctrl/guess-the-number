#Guess the Number
import random
target=random.randint(1,100)
while True:
 userchoice=input("Guess the target or Quit:")
 if userchoice=="Quit":
    break
 userchoice=int(userchoice)
 if userchoice==target:
    print("success:your gussed number is correct")
    break
 elif userchoice>target:
    print("your gussed number was bigger than the target,choose small number ")
 else:
    print("your gussed number was smaller than the target,choose big number ")

print("__GAME OVER__")    
