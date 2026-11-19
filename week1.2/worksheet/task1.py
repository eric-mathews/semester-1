# Worksheet 1.2: Task 1 Solution
import sys
try:
    mark=int(input("enter an integer grade in the range 0 to 100:"))
    if mark<0 or mark>100:
        raise ValueError
    if mark<=39:
        grade="Fail"
    elif mark<=69:
        grade="Pass"
    else:
        grade="Distinction"
    print(f"{mark} is a {grade}")

except ValueError:
    sys.exit("Error: Grade must be an integer between 0 and 100")
