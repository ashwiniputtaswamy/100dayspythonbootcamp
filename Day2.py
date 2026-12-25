----------------------------------------------------------------------------------------------------------------------------------------------------------
# Type casting/Type conversion:
print("Number of letters in your name is "+ str(len(input("What's your name: "))))
Output:
What's your name: Ashwini
Number of letters in your name is 7
-----------------------------------------------------------------------------------------------------------------------------------------------------------
# BMI Calculator
The body mass index (BMI) is a measure used in medicine to see if someone is underweight or overweight. This is the formula used to calculate it:
BMI is equal to the person's weight divided by the person's height squared.
......................................................................................................
height = 1.65 
weight = 84

# Write your code here.
# Calculate the bmi using weight and height.
bmi = weight / (height)**2
print(bmi)
.....................................................................................................
Output:
30.85399449035813
-------------------------------------------------------------------------------------------------------------------------------------------------------------
# Tip Calculator Project
print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))
bill_with_tip = (tip/100)*bill+bill
bill_per_person = round(bill_with_tip/people,2)
print(f"Each person should pay ${bill_per_person}")
.......................................................................................
Output:
Welcome to the tip calculator!
What was the total bill? $153.45
What percentage tip would you like to give? 10 12 15 15
How many people to split the bill? 5
Each person should pay $35.29 
---------------------------------------------------------------------------------------------------------------------------------------------------------------
