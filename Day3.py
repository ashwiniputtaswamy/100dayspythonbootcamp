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
Congratulations, you've got a job at Python Pizza! Your first job is to build an automatic pizza order program.
Based on a user's order, work out their final bill. Use the input() function to get a user's preferences and then add 
up the total for their order and tell them how much they have to pay.
Small pizza (S): $15
Medium pizza (M): $20
Large pizza (L): $25
Add pepperoni for small pizza (Y or N): +$2
Add pepperoni for medium or large pizza (Y or N): +$3
Add extra cheese for any size pizza (Y or N): +$1
Example Interaction
Welcome to Python Pizza Deliveries!
What size pizza do you want? S, M or L: L
Do you want pepperoni on your pizza? Y or N: Y
Do you want extra cheese? Y or N: N
Your final bill is: $28.
******************************************************************************
print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")
bill = 0
if size == "S":
    bill = 15
    if pepperoni == "Y":
        bill += 2
elif size == "M":
    bill = 20
    if pepperoni == "Y":
        bill += 3
else:
    bill = 25
    if pepperoni == "Y":
        bill += 3
if extra_cheese == "Y":
    bill += 1
print(f"Your final bill is: ${bill}")
********************************************************************************
----------------------------------------------------------------------------------------------------------------------------------------------------------
Quiz
What will the following code print?

a = 5
b = 7
 
if a >= b and a != b:
    print("A")
elif not a >= b and a != b:
    print("B")
else:
    print("C")
Output: B
-----------------------------------------------------------------------------------------------------------------------------------------------------------
