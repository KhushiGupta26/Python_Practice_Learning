# INPUT () FUNCTION: This function allows the user to take input from the keyboard as a string.
# A = input ("enter name") # if a is "khushi", then A will store "khushi" as a string

a = input("Enter your name: ")
b = input("Enter your age: ")

print("Your name is " + a)
print("Your age is", b)

# Note: By default, input() function takes input as a string. 
# If you want to take input of other data types like int or float, you need to typecast it.

c = int(input("Enter number 1: "))

d = int(input("Enter number 2: "))

print("Number a is: ", c)
print("Number b is: ", d) 
print("Sum is ", c + d)
print("Sum is " + str(c) + str(d))  #jab string ko add krte toh vo concatenate krta hai.