import random

# Read names from a file

with open("./names.txt") as infile:
    names = [ line.strip() for line in infile ]
chosen =[]
user_input=int(input("enter a number: "))
rand_int=random.randint(0,len(names)) #intialize rand int with starting value
for i in range(user_input):
    if rand_int not in chosen:
        print(names[rand_int])
    chosen.append(rand_int)
    rand_int=random.randint(0,len(names))
# Ask user to enter a number, then randomly choose that many names
# from the list, avoiding any duplicate choices

# Display the chosen names, one per line
