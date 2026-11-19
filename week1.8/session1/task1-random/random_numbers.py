import random

# Get user to input how many random numbers they want
user_input=int(input("enter a number: "))

rand_int=0
for i in range(user_input):
    rand_int=random.randint(0,1000) 
    with open("random.txt","a") as f:
        f.write(str(rand_int)+"\n")
        
    

# Generate this many random numbers

# Write the random numbers to a file named random.txt, one number per line
