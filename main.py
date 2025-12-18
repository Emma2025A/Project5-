# Boring code to identify as security, what you type.
char = input("Enter a single character: ")
if len(char) != 1:
    print("You must only enter one character.")
elif char.isalpha():
    print("The character is a letter.")
elif char.isnumeric():
    print("The character is not a letter, but is a number.")
else:
    print("The character is not a letter or number, but a symbol.")
print("I'm now bored so I'll do another part!\n Comencing now!")
# Choosing two numbers and performes chosen arithmetric operation
num1 = int(input("Enter a numeric value: "))
num2 = int(input("Enter another numeric value: "))
opt = int(input("Choose 1 for addition, choose 2 for subtraction, choose 3 for multiply, choose 4 for divide, choose 5 for modulus, choose 6 for floor divide, and choose 7 for exponentiate."))
if opt not in (1, 2, 3, 4, 5, 6, 7):
    print("Next time enter 1, 2, 3, 4, 5, 6, 7")
elif opt == 1:
    sum1 = num1 + num2
    print(num1, "+", num2, "=", sum1)
elif opt == 2:
    sum2 = num1 - num2
    print(num1, "-", num2, "=", sum2)
elif opt == 3:
    sum3 = num1 * num2
    print(num1, "*", num2, "=", sum3)
elif opt == 4:
    sum4 = num1 / num2
    print(num1, "/", num2, "=", sum4)
elif opt == 5:
    sum5 = num1 % num2
    print(num1, "%", num2, "=", sum5)
elif opt == 6:
    sum6 = num1 // num2
    print(num1, "//", num2, "=", sum6)
elif opt == 7:
    sum7 = num1 ** num2
    print(num1, "**", num2, "=", sum7)
print("Thanks for playing! Don't forget to like and subscribe!")