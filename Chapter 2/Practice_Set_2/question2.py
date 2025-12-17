# Write a python program to find remainder when a number is divided by z.

def find_remainder(number, z):
    remainder = number % z
    return remainder
print("The remainder is:", find_remainder(10, 3))

# OR
number = int(input("Enter a number: "))
z = int(input("Enter the divisor (z): "))
remainder = number % z
print(f"The remainder when {number} is divided by {z} is: {remainder}")