"""
Portfolio Task - Week 1
By submitting this code you are declaring that all work in this file, other than any provided template code, was written and developed by you independently.
Name: Eric Mathews
"""

name = input("What is your name? ")
print(f"Welcome to LeedsBank's savings calculator {name}! ")
try:
    saving= int(input("How much are you saving per month? "))
    print(f"Annually you save {12*saving}")
    print(f"The total you have is {(12*saving*1.008):.2f}")
except:
    print("invalid amount (integers only)")

# Ask the user to input an amount they want to save every month - this should be an integer.
# Validate that they have entered an integer.


# Calculate the total amount of money they will have saved by the end of the year (amount per month multiplied by 12).
# print this out for the user with a suitable message.


# Calculate the total amount of money including interest (0.8% of the final annual amount) they will have saved in a year.
# print this out in the format £X.XX (to two decimal places).

