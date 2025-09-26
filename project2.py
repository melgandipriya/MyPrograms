import random

n=random.randint(1,100)
a=-1
guesses=0
while a!=n:
    guesses+=1
    a=int(input("Guess a number : "))
    if a<n:
        print("higher number pleas")
    else:
        print("lower number please")

    
print(f" congratulation  You have guess the number {n} in {guesses} attempt")