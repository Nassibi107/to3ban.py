# ============================================================
#                    PYTHON TUPLES
# ============================================================
#
# A Tuple is a collection of items.
#
# Main characteristics of Tuples:
#
# [1] Tuple items are usually enclosed in parentheses ()
# [2] Parentheses can sometimes be omitted
# [3] Tuples are ordered
# [4] We use indexes to access Tuple items
# [5] Tuples are immutable
# [6] Tuples allow duplicate values
# [7] Tuples can contain different data types
# [8] Many operators used with Lists and Strings also work
#     with Tuples
#
# ============================================================


# ============================================================
# 1. Tuple Syntax
# ============================================================
#
# The normal syntax is:
#
#     my_tuple = (item1, item2, item3)
#
# Example:
# ============================================================

myAwesomeTupleOne = ("Osama", "Ahmed")

print(myAwesomeTupleOne)

# Output:
# ('Osama', 'Ahmed')


# ============================================================
# 2. Tuple Without Parentheses
# ============================================================
#
# Python allows us to create a Tuple without writing ().
#
# This is called Tuple Packing.
# ============================================================

myAwesomeTupleTwo = "Osama", "Ahmed"

print(myAwesomeTupleTwo)

print(type(myAwesomeTupleTwo))

# Output:
# ('Osama', 'Ahmed')
# <class 'tuple'>


# ============================================================
# 3. Checking the Tuple Type
# ============================================================

myAwesomeTupleOne = ("Osama", "Ahmed")
myAwesomeTupleTwo = "Osama", "Ahmed"

print(type(myAwesomeTupleOne))
print(type(myAwesomeTupleTwo))

# Both are:
# <class 'tuple'>


# ============================================================
# 4. Tuple Indexing
# ============================================================
#
# Tuples are ordered, so every item has an index.
#
# Example:
#
# myTuple = (10, 20, 30, 40, 50)
#
# Index:
#          0   1   2   3   4
#
# Value:
#         10  20  30  40  50
#
# Negative indexes:
#
#         -5  -4  -3  -2  -1
#          10  20  30  40  50
#
# ============================================================

myAwesomeTupleThree = (1, 2, 3, 4, 5)

print(myAwesomeTupleThree[0])
# 1

print(myAwesomeTupleThree[2])
# 3

print(myAwesomeTupleThree[-1])
# 5

print(myAwesomeTupleThree[-3])
# 3


# ============================================================
# 5. Tuple Is Immutable
# ============================================================
#
# Immutable means:
#
#     You CANNOT change, add, or delete items directly.
#
# Example:
# ============================================================

myAwesomeTupleFour = (1, 2, 3, 4, 5)

# This will cause an error:
#
# myAwesomeTupleFour[2] = "Three"
#
# Error:
# TypeError: 'tuple' object does not support item assignment
#
#
# Why?
#
# Because Tuples are IMMUTABLE.
# ============================================================


# ============================================================
# 6. You Cannot Add an Item Directly
# ============================================================
#
# Tuples do not have append() or insert().
#
# The following will NOT work:
#
# myTuple.append(6)
#
# myTuple.insert(0, 10)
#
# Because Tuple is immutable.
# ============================================================


# ============================================================
# 7. You Cannot Delete an Item Directly
# ============================================================
#
# You cannot delete one item from a Tuple using del with index.
#
# Example:
#
# myTuple = (1, 2, 3)
#
# del myTuple[0]
#
# This causes an error.
#
# However, you CAN delete the entire Tuple:
# ============================================================

myTuple = (1, 2, 3)

del myTuple

# Now myTuple no longer exists.


# ============================================================
# 8. Tuple Can Contain Different Data Types
# ============================================================
#
# A Tuple can contain:
#
# - Strings
# - Integers
# - Floats
# - Booleans
# - Lists
# - Other Tuples
# - etc.
# ============================================================

myAwesomeTupleFive = (
    "Osama",
    "Osama",
    1,
    2,
    3,
    100.5,
    True
)

print(myAwesomeTupleFive)

print(myAwesomeTupleFive[0])
# Osama

print(myAwesomeTupleFive[1])
# Osama

print(myAwesomeTupleFive[-1])
# True


# ============================================================
# 9. Tuple Allows Duplicate Values
# ============================================================
#
# Tuples do NOT require unique values.
#
# You can have the same value multiple times.
# ============================================================

names = ("Osama", "Ahmed", "Osama", "Ali", "Osama")

print(names)

# Output:
# ('Osama', 'Ahmed', 'Osama', 'Ali', 'Osama')


# ============================================================
# 10. Tuple Length - len()
# ============================================================
#
# len() returns the number of items in a Tuple.
# ============================================================

myTuple = ("A", "B", "C", "D")

print(len(myTuple))
# 4


# ============================================================
# 11. Tuple count()
# ============================================================
#
# count() tells us how many times a value appears.
# ============================================================

myTuple = ("Osama", "Ahmed", "Osama", "Ali", "Osama")

print(myTuple.count("Osama"))
# 3

print(myTuple.count("Ahmed"))
# 1


# ============================================================
# 12. Tuple index()
# ============================================================
#
# index() returns the position of the FIRST occurrence
# of a value.
# ============================================================

myTuple = ("Osama", "Ahmed", "Ali", "Mohamed")

print(myTuple.index("Ali"))
# 2


# ============================================================
# 13. Tuple Concatenation
# ============================================================
#
# We can combine Tuples using the + operator.
# ============================================================

tupleOne = (1, 2, 3)
tupleTwo = (4, 5, 6)

tupleThree = tupleOne + tupleTwo

print(tupleThree)

# Output:
# (1, 2, 3, 4, 5, 6)


# ============================================================
# 14. Tuple Repetition
# ============================================================
#
# We can repeat a Tuple using *.
# ============================================================

myTuple = ("A", "B")

print(myTuple * 3)

# Output:
# ('A', 'B', 'A', 'B', 'A', 'B')


# ============================================================
# 15. Check if an Item Exists
# ============================================================
#
# We can use:
#
#     in
#
# to check if an item exists in a Tuple.
# ============================================================

myTuple = ("Osama", "Ahmed", "Ali")

print("Osama" in myTuple)
# True

print("Mohamed" in myTuple)
# False


# We can also use "not in"

print("Mohamed" not in myTuple)
# True


# ============================================================
# 16. Loop Through a Tuple
# ============================================================
#
# We can use a for loop to access every item.
# ============================================================

myTuple = ("Osama", "Ahmed", "Ali")

for name in myTuple:
    print(name)

# Output:
# Osama
# Ahmed
# Ali


# ============================================================
# 17. Tuple Unpacking
# ============================================================
#
# We can assign Tuple values to different variables.
#
# Example:
# ============================================================

myTuple = ("Osama", "Ahmed", "Ali")

name1, name2, name3 = myTuple

print(name1)
# Osama

print(name2)
# Ahmed

print(name3)
# Ali


# ============================================================
# 18. Single-Item Tuple
# ============================================================
#
# IMPORTANT:
#
# This is NOT a Tuple:
#
#     myTuple = ("Osama")
#
# Python sees it as a String.
#
# To create a Tuple with ONE item,
# we need a comma.
# ============================================================

myTuple = ("Osama")

print(type(myTuple))
# <class 'str'>


# Correct:

myTuple = ("Osama",)

print(type(myTuple))
# <class 'tuple'>


# The comma is what makes it a Tuple.


# ============================================================
# 19. List vs Tuple
# ============================================================
#
# LIST
# ----
# []
#
# Example:
#
# myList = [1, 2, 3]
#
# Lists are mutable.
# You can:
#     - add items
#     - remove items
#     - change items
#
#
# TUPLE
# -----
# ()
#
# Example:
#
# myTuple = (1, 2, 3)
#
# Tuples are immutable.
# You cannot directly:
#     - add items
#     - remove items
#     - change items
#
# ============================================================


# ============================================================
# 20. Converting List to Tuple
# ============================================================
#
# We can use tuple() to convert a List into a Tuple.
# ============================================================

myList = [1, 2, 3, 4]

myTuple = tuple(myList)

print(myTuple)
# (1, 2, 3, 4)

print(type(myTuple))
# <class 'tuple'>


# ============================================================
# 21. Converting Tuple to List
# ============================================================
#
# We can use list() to convert a Tuple into a List.
# ============================================================

myTuple = (1, 2, 3, 4)

myList = list(myTuple)

print(myList)
# [1, 2, 3, 4]

print(type(myList))
# <class 'list'>


# ============================================================
# 22. Nested Tuples
# ============================================================
#
# A Tuple can contain another Tuple.
# ============================================================

myTuple = (
    "Osama",
    "Ahmed",
    (10, 20, 30)
)

print(myTuple)

# Access the nested Tuple:

print(myTuple[2])
# (10, 20, 30)

# Access an item inside the nested Tuple:

print(myTuple[2][1])
# 20


# ============================================================
# 23. Tuple Slicing
# ============================================================
#
# We can use slicing just like Lists and Strings.
#
# Syntax:
#
#     tuple[start:end]
#
# The end index is NOT included.
# ============================================================

numbers = (0, 1, 2, 3, 4, 5)

print(numbers[1:4])
# (1, 2, 3)

print(numbers[:3])
# (0, 1, 2)

print(numbers[3:])
# (3, 4, 5)

print(numbers[::-1])
# (5, 4, 3, 2, 1, 0)
# Tuple Destruct

a = ("A", "B", 4, "C")

x, y, _, z = a

print(x) # A
print(y) # B
print(z) # C

# ============================================================
# 24. Important Tuple Methods
# ============================================================
#
# Tuples have fewer methods than Lists because they are
# immutable.
#
# The two main Tuple methods are:
#
#     count()
#     index()
#
# Example:
#
# myTuple.count(value)
# myTuple.index(value)
#
# ============================================================


# ============================================================
#                  QUICK SUMMARY
# ============================================================
#
# Tuple:
#     - Ordered
#     - Indexed
#     - Immutable
#     - Allows duplicates
#     - Can contain different data types
#     - Supports slicing
#     - Supports loops
#     - Supports + and *
#
#
# Important methods:
#
# count()
#     Count how many times an item appears.
#
# index()
#     Find the index of the first occurrence.
#
#
# Useful functions:
#
# len()
#     Get the number of items.
#
# tuple()
#     Convert another iterable into a Tuple.
#
# list()
#     Convert a Tuple into a List.
#
# ============================================================


# ============================================================
#                    PRACTICE
# ============================================================
#
# Try to solve these exercises yourself.
#
# 1. Create a Tuple containing:
#       "Ahmed", "Ali", "Osama"
#
# 2. Print the first item.
#
# 3. Print the last item using a negative index.
#
# 4. Count how many times "Ahmed" appears.
#
# 5. Find the index of "Ali".
#
# 6. Check if "Mohamed" exists in the Tuple.
#
# 7. Create a Tuple containing only one item.
#
# 8. Create two Tuples and combine them using +.
#
# 9. Convert a Tuple into a List.
#
# 10. Convert a List into a Tuple.
#
# 11. Create a nested Tuple and access an item inside it.
#
# ============================================================