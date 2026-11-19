
# Worksheet 1.2: Task 2 Solution
import sys
def read_numbers():

    """
    Prompts the user to enter a series of numbers on a single line,
    separated from each other by spaces.

    Returns a list of float values corresponding to the numbers that were
    input by the user.
    """
    line = input("Enter some numbers, separated by spaces: ")
    numbers = [float(item) for item in line.split()]
    return numbers

def main():
    numbers=read_numbers()
    #check if numbers empty or not
    if len(numbers)<1:
        sys.exit("Error: no numbers provided")
    numbers.sort()
    sum=0
    num_range=max(numbers)-min(numbers)
    #sum to find mean
    for i in range(0,len(numbers)):
        sum+=numbers[i]
    #find middle of list to find median
    
    if len(numbers)%2==0:
        middle_index=int(len(numbers)/2)
        median=(numbers[middle_index]+numbers[middle_index-1])/2
    else:
        if len(numbers)==1:
                middle=0
        else:
                middle=int((len(numbers)/2)//1)
        median = numbers[middle]
    print(f"Mean = {sum/len(numbers)}")
    print(f"Minimum = {min(numbers)}")
    print(f"Maximum = {max(numbers)}")
    print(f"Median = {median}")
 
if __name__=="__main__":
    main()