# Airthmetic Operators
a = 10
b = 3
c = a + b
print(c)

# Assignment Operators
a = 4-2 # Assign 4-2 in a
b = 3
# b += 3  #Increment b by 3 and then assign the value to b
# b *= 3  #Multiply b by 3 and then assign the value to b
# b -= 3  #Decrement b by 3 and then assign the value to b
b /= 3  #Divide b by 3 and then assign the value to b
print(b)

# Comparison Operators
x = 5<4 #Checks if 5 is less than 4
y = 5!=4 #Checks if 5 is not equal to 4
z = 5==4 #Checks if 5 is equal to 4
print(y)  #Prints True because 5 is not equal to 4
print(x)  #Prints False because 5 is not less than 4
print(z)  #Prints False because 5 is not equal to 4




# Logical Operators
e = True or False
# Truth table of 'or' 
# OR me ek bhi True ho, toh result True hota hai.
print("True or False is ", True or False)
print("True or True is ", True or True)
print("False or True is ", False or True)
print("False or False is ", False or False)

# Truth table of 'and' 
# AND me dono True hone chahiye, tabhi result True hota hai.
print("True and False is ", True and False)
print("True and True is ", True and True)
print("False and True is ", False and True)
print("False and False is ", False and False)

# NOT ulta kar deta hai.
# not True   # False
# not False  # True
print(not(True))

# REAL LIFE EXAMPLE OF LOGICAL OPERATORS
age = 20
has_id = True

if age > 18 and has_id:
    print("Entry allowed")
else:
    print("Entry not allowed")
# Here, both conditions must be true for entry to be allowed.

