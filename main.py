import random


'''
1 for snake
-1 for water
0 for gun
'''

computer=random.choice([-1,1,0])
youchoose=input("Please choose your option: ")
yourDictionary={"s" : 1,"w" : -1,"g" : 0}
reversedict={1:"snake",-1:"water",0:"gun"}

you=yourDictionary[youchoose]
print(f"you choose {reversedict[you]}\nComputer choose {reversedict[computer]} ")

if computer==you:
    print("its a draw")

else:
    if computer==-1 and you==0:
        print("You loose")
    elif computer==-1 and you==1:
        print("You win")
    elif computer==0 and you==-1:
        print("You win")
    elif computer==0 and you==1:
        print("You loose")
    elif computer==1 and you==0:
        print("You win")
    elif computer==1 and you==-1:
        print("You loose")
    else:
        print("something was wrong")