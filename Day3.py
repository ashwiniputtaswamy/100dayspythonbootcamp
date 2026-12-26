--------------------------------------------------------------------------------------------------------------------------------------------------------
# Nested if-else

print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age? "))
    if age <= 18:
        print("$7 ticket")
    else:
        print('$12 ticket')
else:
    print("Sorry you have to grow taller before you can ride.")
Output:
Welcome to the rollercoaster!
What is your height in cm? 180
You can ride the rollercoaster
What is your age? 19
$12 ticket
----------------------------------------------------------------------------------------------------------------------------------------------------------
BMI Calculator with Interpretations
Add some if/elif/else statements to the BMI calculator so that it interprets the BMI values calculated.
If the bmi is under 18.5 (not including), print out "underweight"
If the bmi is between 18.5 (including) and 25 (not including), print out "normal weight"
If the bmi is 25 (including) or over, print out "overweight"

weight = 85
height = 1.85

bmi = weight / (height ** 2)

# 🚨 Do not modify the values above
# Write your code below 👇
if bmi < 18.5:
    print("underweight")
elif bmi < 25:
    print("normal weight")
else:
    print("overweight")
Output:
normal weight
-------------------------------------------------------------------------------------------------------------------------------------------------------------
# Nested if elif else, multiple if's

print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill = 0
if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age? "))
    if age <= 12:
        bill = 5
        print("Please pay $5.")
    elif age <= 18:
        bill = 7
        print("Please pay $7.")
    else:
        bill = 12
        print("Please pay $12.")
    wants_photo = input("type y or n to want photo which costs $3")
    if wants_photo == "y":
        bill += 3

    print(f"Your total bill is ${bill}")
else:
    print("Sorry you have to grow taller before you can ride.")
Output:
What is your height in cm? 180
You can ride the rollercoaster
What is your age? 21
Please pay $12.
type y or n to want photo which costs $3y
Your total bill is $15
--------------------------------------------------------------------------------------------------------------------------------------------------------------
