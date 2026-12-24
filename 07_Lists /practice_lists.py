# 28. Program to Create and view elements of a list.

list = ["ayush", 319, 12612650, "VIT"] 
print(list[0])
print(list[2])

# 30. Program to access List Index and Values 

list = ["ayush", 319, 12612650, "VIT"]
print(list.index("ayush"))
print(list[0])

# 31. Program to add two Lists. 

list1 = [1, 2, 3, 4]
list2 = [5, 6, 7]
list1.append(list2) 
print(list1) # [1, 2, 3, 4, [5, 6, 7]]

list3 = [1, 2, 3, 4]
list4 = [5, 6, 7]
list3.extend(list4)
print(list3) # [1, 2, 3, 4, 5, 6, 7]

# 32. Program to check if a List is Empty or Not. 



# 33. Program to Find the Largest Number in a List. 

# Method 1
list = [1, 2, 3, 4]
largest = max(list)
print("Largest =", largest)

# Method 2
list = [23, 54, 794, 204, 654]

max = list[0]
for number in list[1:]:
    if number > max:
        max = number
print(max)

# 34. Program to Find the Second Largest Number in a List. 

# 35. Program to Put Even and Odd elements in a List into Two Different Lists.

# 36. Program to Find all Numbers in a Range which are Perfect Squares and Sum of all Digits in the Number is Less than 10.

# 37. Program to Generate Random Numbers from 1 to 20 and Append Them to the List. 

# 38. Program to Remove the Duplicate Items from a List. 
