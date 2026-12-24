----------------------------------------------------------------------------------------------------------------------------------------------------------------
print("Hello " + input("What's your name?") + "!")
Output:
What's your name? Ashwini
Hello Ashwini!
-----------------------------------------------------------------------------------------------------------------------------------------------------------------
print("length is",len(input("What's your name? ")))
Output:
What's your name? Ashwini
length is 7
----------------------------------------------------------------------------------------------------------------------------------------------------------------
Coding Exercise:
We have 2 variables glass1 and glass2. glass1 contains milk and glass2 contains juice. Write 3 lines of code to switch the contents of the variables. 
You are not allowed to type the words "milk" or "juice". You are only allowed to use variables to solve this exercise.
Output:
glass1 = "milk"
glass2 = "juice"

temp = glass2
glass2 = glass1

glass1 = temp
print(glass1)
print(glass2)
--------------------------------------------------------------------------------------------------------------------------------------------------------------
Band Name Generator Project:
1. Create a greeting for your program.
2. Ask the user for the city that they grew up in and store it in a variable.
3. Ask the user for the name of a pet and store it in a variable.
4. Combine the name of their city and pet and show them their band name.
...........................................................................................
print("Welcome to the band name generator")
city = input("What's the name of the city you grew up in?\n")
pet = input("What's your pet name?\n")
print("Your band name could be " + city + " " + pet)
Output:
Welcome to the band name generator
What's the name of the city you grew up in?
Texas
What's your pet name?
Tom
Your band name could be Texas Tom
----------------------------------------------------------------------------------------------------------------------------------------------------------------
