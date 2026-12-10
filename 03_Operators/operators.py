# Arithmetic Operators 

x = 15
y = 4

print(x + y) # 19
print(x - y) # 12
print(x * y) # 60
print(x / y) # 3.75 ('/' always return float )
print(x % y) # 3
print(x ** y) # 50625
print(x // y) # 3

# Examples (Arithmetic Operators):

# 1. Calculating area of a circle
radius = 10                                 # radius of a circle
area_of_circle = 3.14 * radius ** 2         # two * sign means exponent or power
print('Area of a circle:', area_of_circle)

# 2. Calculating area of a rectangle
length = 10
width = 20
area_of_rectangle = length * width
print('Area of rectangle:', area_of_rectangle)

# 3. Calculating a weight of an object
mass = 75
gravity = 9.81
weight = mass * gravity
print(weight, 'N')                         # Adding unit to the weight

# 4. Calculate the density of a liquid
mass = 75 # in Kg
volume = 0.075 # in cubic meter
density = mass / volume # 1000 Kg/m^3
print(density, 'Kg/m^3') # Adding unit to the density


# Relational Operator

x = 5
y = 3

print(x == y)
print(x != y)
print(x > y)
print(x < y)
print(x >= y)
print(x <= y)



# Logical Operator

x = 5
print(x > 0 and x < 10) # 'and' - Both Conditions True then only True

x = 5
print(x < 5 or x > 10) # 'or' - True if one of two Condition is True

x = 5
print(not(x > 3 and x < 10)) # 'not' - Reverse the Result

  # Chain Relational Operator
x = 5
print(1 < x < 10)
print(1 < x and x < 10)



# Bitwise Operator

a = 5 # 0101
b = 3 # 0011
print(a & b) # '&' 'AND' - Sets each bit to 1 if both bits are 1 ( 0101 & 0011 = 0001 (1) ) Output: 1

a = 5 # 0101
b = 3 # 0011
print(a | b) # '|' 'OR' - Sets each bit to 1 if one of two bits is 1 ( 0101 | 0011 = 0111 (7) ) Output: 7

a = 5 # 0101
b = 3 # 0011
print(a ^ b) # '^' 'XOR' - Sets each bit to 1 if only one of two bits is 1 ( 0101 ^ 0011 = 0110 (6) ) Output: 6

a = 5 # 0101
print(~a) # '~' 'NOT' - 	Inverts all the bits ( ~ a = -(a + 1) = -6 ) Output: -6

a = 5 # 0101
print(a<<1) # '<<' 'Left Shift' - Shifts bits toward the left ( 0101 << 1 = 1010 (10) ) Output: 10

a = 10 # 1010
print(a>>1) # '>>' 'Right Shift' - Shifts bits towards the right ( 1010 >> 1 = 0101 (5) ) Output: 5

a = 5
b = 3
print("AND =", a & b)
print("OR =", a | b)
print("XOR =", a ^ b)
print("NOT =",~a)
print("Left Shift =", a << 1)
print("Right Shift =", a >> 1)



# Other/Stray Operators

# Assignment Operators: = += -= *= /=

x = 10
x += 5 # x = x + 5
print(x) # Output: 15


# Identity Operators: is is not

# 1) is : The 'is' operator returns 'True' if both variables point to the same object in memory address

x = ["apple", "banana"]
y = ["apple", "banana"]
z = x

print(x is z) # True
print(x is y) # False
print(x == y) # True

# 2) is not: The 'is not' operator returns 'True' if both variables do not point to the same object

x = ["apple", "banana"]
y = ["apple", "banana"]

print(x is not y) # True

# Difference Between is and ==

x = [1, 2, 3]
y = [1, 2, 3]

print(x == y) # True (== - Checks if the values of both variables are equal)
print(x is y) # False (is - Checks if both variables point to the same object in memory)


# Membership Operators: in not in

# They are used to check whether a value exists in a sequence.

numbers = [10, 20, 30]
print(20 in numbers) # True
print(50 not in numbers) # True



# Operator Precedence
# Operator precedence describes the order in which operations are performed.

print(100 + 5 * 3) 

# Precedence Order
# The precedence order is described below, starting with the highest precedence at the top:

# () - 	Parentheses
# ** - Exponentiation
# (*  /  //  % ) - Multiplication, division, floor division, and modulus
# ( + - ) - Addition , Subtraction

print(10 + 5 * 2) # 20
print((10 + 5) * 2) # 30



# Mathematical Functions

# Built-in Math Functions

# (min() , max() ): The 'min()' and 'max()' functions can be used to find the lowest or highest value in an iterable.
x = min(5, 10, 25) # min = 5
y = max(5, 10, 25) # max = 25

print(x) # 5
print(y) # 25

# abs() : The abs() function returns the absolute (positive) value of the specified number or operation.
x = abs(-7.25)
print(x) # 7.25

x = 25
y = 35
absolute_diff = abs(x - y)
print("Absolute Difference: ", absolute_diff) # Absolute Difference: 10

# pow() : The pow(x, y) function returns the value of x to the power of y.
x = pow(4, 3) 
print(x) # 54


# The Math Module
import math

# Square Root math.sqrt()
import math
result = math.sqrt(25)
print(result) # 5

# Power math.pow()
import math
result = math.pow(2, 3) # 2**3 = 8.0
print(result) # 8.0 (Always returns float value)

# Floor & Ceiling Functions

# math.floor(): Returns the floor value.
import math
print(math.floor(4.8)) # 4

# math.ceil(): Returns the ceiling value.
import math
print(math.ceil(4.2)) # 5

# Example: 
# Calculate the square root and power.
import math
number = 25
print("Square Root =", math.sqrt(number)) 
print("Power =", math.pow(number, 2))

# Calculate Distance From Orign [Formula: ( d = √(x² + y²) )
import math
x = float(input("Enter a number x : "))
y = float(input("Enter a number y : "))
d = math.sqrt((x**2) + (y**2)) 
print("Distance from Orign: ",d)



# Trigonometric Function 

# Sine Function — math.sin()

import math
angle = math.pi / 2
result = math.sin(angle)
print(result) # 1.0

# Tangent Function — math.tan()

import math
angle = math.pi / 4
result = math.tan(angle)
print(result) # Output: Aproximately 1

# Cosine Function — math.cos()

import math
angle = 0
result = math.cos(0)
print(result) # 1.0

# Angles in Radians: Python's trigonometric functions use angles in radians.

# Degree to Radian Conversion

import math
angle = math.radians(30) # math.radians() converts degree to radians
print(math.sin(angle)) # Aprosimately 0.5


# Example:

#1
import math
angle = math.radians(60)
print("Sine =", math.sin(angle))
print("Cosine =", math.cos(angle))
print("Tangent =", math.tan(angle))

#2 Calculate a component of force. Formula: Vertical Component = Force × sin(θ)

import math
F = 100
angle = math.radians(30)
vertical = F * math.sin(angle)
print("Vertical Component: ", vertical) # Vertical Component = 50.0



# Random Number Functions

# Import the module:

import random # Random number functions are used to generate random values.

# random.randint(): The random.randint() function generates a random integer between the specified limits.
# Syntax: random.randint(start, end)

import random
number = random.randint(1, 20)
print(number)

# generate multiple random numbers

import random
for i in range(5):
    x = random.randint(1,20)
    print(x)

# Random Number Example:

# 1. Generate random numbers and store them in a list.

import random
numbers = []
for i in range(5):
    number = random.randint(1,20)
    numbers.append(number)
print(numbers)

# 2. Write a program to generate a random integer between 1 and 100.

import random 
number = random.randint(1, 100)
print("Random Number (1 to 100) =",number)






