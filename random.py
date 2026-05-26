import random
playing = true
number = str(random.randit(0,20))
print("you will get a number from 1 to 20 and you have to guess the number i chose") 
print("the game ends when you get 5 points (you get one point for every number you score)")
while playing:
    guess = input("give me you best guess \n")
    if number == guess:
        print("you win the game")
        print("your number was",number break)
 else:
            print("try again next time \n")