print('''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`." . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
choice1=input("you are at a crossxroad,where do you wanna go ?Type 'left' or 'right'.\n").lower()
if choice1=="left" or choice1=="left":
    choice2=input('You have come to the lake ,there is an island in the middle of the lake .type "wait"to wait for a boat "swim"to swim\n').lower()
    if choice2=="wait":
        choice3=input("You have come to the island.There are 3 doors one red,one yellow,one blue.Which do you choose?\n").lower()
        if choice3=="red":
            print("Its room full of fire .Game over")
        elif choice3=="yellow":
            print("You found the treausre YOU WIN!!!!")   
        elif choice3=="blue":
            print("YOU enter a room with beast.Game over")
    else:
       print("Doesnot exit")
       print("You get attacked by a fish.GAme over")     
else:
    print("You fell in a hole.Game over.")    
