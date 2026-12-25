# Lists 

## What is a list?
Imagine that you are maintaining the marks of five students.

Without a list, you might write:
```
student1 = 80
student2 = 75
student3 = 90
student4 = 85
student5 = 95
```
This becomes difficult when you have hundreds of students.

Instead, Python provides a list:
```
marks = [80, 75, 90, 85, 95]
print(marks)
```
```
Output:
[80, 75, 90, 85, 95]
```

### A list is a collection of multiple values stored under one variable name.

## Properties of lists

1. Ordered — elements maintain their positions.
2. Mutable — elements can be changed.
3. Indexed — each element has an index.
4. Allows duplicates.
5. Allows different data types.
6. Can contain other lists.

### Creating lists

```
# Empty list
numbers = []

# List containing integers
marks = [80, 90, 75, 85]

# List containing strings
names = ["Aarav", "Riya", "Kabir"]

# Mixed data types
data = [10, "Python", 20.5, True]

# Duplicate elements
numbers = [10, 20, 10, 30, 20]

print(numbers)
```

You can also create a list using list():
```
numbers = list((10, 20, 30))
print(numbers)
```

### Accessing list elements — indexing

Indexing means accessing an element using its position.

Python indexing starts from 0, not 1.

Example:
```
 [10, 20, 30, 40, 50]
  0    1   2   3   4
```

