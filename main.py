import random 

rn = random.randint(1,100)
hiscore = 0
i = -1
guess = 0
print(f"The HighScore is {hiscore}")
while(i!=rn):
    i = int(input("Enter Your Value : "))
    if(i >rn):
        print("Guess Lower ")
        guess +=1
    elif(i<rn):
        print("Guess Higher ")
        guess +=1
    
print(f"The Number Is {rn} and Your Guesses are {guess}")
if(hiscore == 0):
    hiscore += guess
    print(hiscore)
elif(guess > hiscore):
    hiscore += guess
    print(hiscore)