Name = input("Enter your name: ")
try:
    int(Name)
    print("You entered a number.")
except:
    print(f"Hello, {Name} Welcome!")

#Minutes to seconds convertion
minute = input("Enter time in minutes: ")
try:
    seconds = float(minute) * 60
    print(f"The time is: {seconds} in seconds")
except ValueError:
    print("Please enter a valid number for minutes.")

# Check if number is positive or negative
Number_input = input('Enter a number: ')

try: 
    Number = float(Number_input)
    if Number > 0:
        print("Number is positive")
    else:
        print("Number is negative")
except ValueError:
        print("Enter a valid number: ")

#Check if string contains specific word
x = input("Enter a sentence: ")
y = input("Enter word: ")
print(y in x)

#Calculate simple interest
try:
     p = float(input("Enter principal: "))
     r = float(input("Enter rate: "))
     t = float(input("Enter time: "))
     print(f"The simple interest is: {p * r * t}")
except ValueError:
    print("Enter a valid number: ")

#Check if string starts with a vowel
word = input("Enter a word: ")
letter = word.split()
if word.startswith == "a":
    print(True)
else:
    print(False)