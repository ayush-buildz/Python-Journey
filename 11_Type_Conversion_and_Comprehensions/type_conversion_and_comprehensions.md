# TYPE CONVERSION

### First understand what a data type is 
A data type tells Python what kind of value a variable stores.

For example:
```python
age = 18
price = 99.50
name = "Aarav"
is_student = True

print(type(age))
print(type(price))
print(type(name))
print(type(is_student))
```

Output:
```
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
```
Here: 

<img width="606" height="204" alt="image" src="https://github.com/user-attachments/assets/c310114d-81dc-4c01-a46d-882ee1454733" />

Now imagine you receive the value "18" from a form.

Although it looks like a number, Python treats it as text because it is inside quotation marks.
```python
age = "18"

print(type(age))
```

Output:
```
<class 'str'>
```

You cannot safely perform mathematical calculations on text as if it were a number.

This is where type conversion becomes important.

### What is type conversion?
Type conversion means changing a value from one data type into another.

For example:
```python
age = "18"

age = int(age)

print(age)
print(type(age))
```

Output:
```
18
<class 'int'>
```

We converted a string into an integer.

There are two types of type conversion in Python:
1. Implicit type conversion.
2. Explicit type conversion.

## Implicit type conversion
Implicit means automatic.

Python itself changes a data type when it needs to perform an operation safely.

Your college PDF demonstrates this with an integer and a float.
x = 10
y = 10.6

print(type(x))
print(type(y))

result = x + y

print(result)
print(type(result))


Output:
<class 'int'>
<class 'float'>
20.6
<class 'float'>


Understand what happened
Initially:
x = 10       # int
y = 10.6     # float


When Python performs:
result = x + y


It converts the integer 10 into a float-compatible value.

Conceptually:
10.0 + 10.6 = 20.6


The final result is a float.
