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
