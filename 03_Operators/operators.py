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

# Precedence Order
# The precedence order is described below, starting with the highest precedence at the top:

# () - 	Parentheses
# ** - Exponentiation
# (*  /  //  % ) - Multiplication, division, floor division, and modulus
# ( + - ) - Addition , Subtraction

