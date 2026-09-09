# ============================================================
#                 PYTHON LISTS - METHODS
# ============================================================
#
# A list is a collection of items.
# Lists:
#   - Can contain different data types
#   - Are ordered
#   - Are changeable (mutable)
#   - Allow duplicate values
#
# Example:
#
# my_list = ["Osama", "Ahmed", "Sayed"]
#
# Index:
#          0        1        2
#       "Osama"  "Ahmed"  "Sayed"
#
# ============================================================


# ============================================================
# 1. append()
# ============================================================
#
# append() adds ONE item to the END of a list.
#
# Syntax:
#     list.append(item)
#
# Important:
# append() always adds the item as ONE element.
# ============================================================

myFriends = ["Osama", "Ahmed", "Sayed"]

myFriends.append("Alaa")

print(myFriends)
# ['Osama', 'Ahmed', 'Sayed', 'Alaa']


# append() can add different data types

myFriends.append(100)
myFriends.append(150.200)
myFriends.append(True)

print(myFriends)
# ['Osama', 'Ahmed', 'Sayed', 'Alaa', 100, 150.2, True]


# append() can also add another list.
# In this case, the entire list becomes ONE element.

myOldFriends = ["Haytham", "Samah", "Ali"]

myFriends.append(myOldFriends)

print(myFriends)

# The result looks like:
#
# [
#     'Osama',
#     'Ahmed',
#     'Sayed',
#     'Alaa',
#     100,
#     150.2,
#     True,
#     ['Haytham', 'Samah', 'Ali']
# ]


# Access the nested list

print(myFriends[7])
# ['Haytham', 'Samah', 'Ali']


# Access an item inside the nested list

print(myFriends[7][2])
# Ali
#
# Explanation:
#
# myFriends[7]
#     -> gives ['Haytham', 'Samah', 'Ali']
#
# myFriends[7][2]
#     -> gets item number 2 from that list
#     -> 'Ali'


# ============================================================
# 2. extend()
# ============================================================
#
# extend() adds MULTIPLE items to the end of a list.
#
# Unlike append(), extend() does NOT create a nested list.
#
# Syntax:
#     list.extend(iterable)
# ============================================================

a = [1, 2, 3, 4]
b = ["A", "B", "C"]
c = ["One", "Two"]

a.extend(b)
a.extend(c)

print(a)
# [1, 2, 3, 4, 'A', 'B', 'C', 'One', 'Two']


# ------------------------------------------------------------
# append() vs extend()
# ------------------------------------------------------------

list1 = [1, 2, 3]
list2 = [4, 5, 6]

list1.append(list2)

print(list1)
# [1, 2, 3, [4, 5, 6]]
#
# append() adds the whole list as ONE item.


list1 = [1, 2, 3]
list2 = [4, 5, 6]

list1.extend(list2)

print(list1)
# [1, 2, 3, 4, 5, 6]
#
# extend() adds the elements individually.


# ============================================================
# 3. remove()
# ============================================================
#
# remove() deletes the FIRST occurrence of a specific value.
#
# Syntax:
#     list.remove(value)
#
# If the value does not exist, Python raises:
#     ValueError
# ============================================================

x = [1, 2, 3, 4, 5, "Osama", True, "Osama", "Osama"]

x.remove("Osama")

print(x)
# [1, 2, 3, 4, 5, True, 'Osama', 'Osama']
#
# Only the FIRST "Osama" was removed.


# To remove another "Osama", call remove() again.

x.remove("Osama")

print(x)
# [1, 2, 3, 4, 5, True, 'Osama']


# ============================================================
# 4. sort()
# ============================================================
#
# sort() sorts the list.
#
# By default:
#     Smallest -> Largest
#
# Syntax:
#     list.sort()
#
# To sort in reverse order:
#     list.sort(reverse=True)
#
# Important:
# sort() changes the original list.
# ============================================================

y = [1, 2, 100, 120, -10, 17, 29]

y.sort()

print(y)
# [-10, 1, 2, 17, 29, 100, 120]


# Reverse sorting

y.sort(reverse=True)

print(y)
# [120, 100, 29, 17, 2, 1, -10]


# ------------------------------------------------------------
# Sorting strings
# ------------------------------------------------------------

names = ["Ziad", "Ahmed", "Osama", "Ali"]

names.sort()

print(names)
# ['Ahmed', 'Ali', 'Osama', 'Ziad']


# Reverse alphabetical order

names.sort(reverse=True)

print(names)
# ['Ziad', 'Osama', 'Ali', 'Ahmed']


# ============================================================
# 5. reverse()
# ============================================================
#
# reverse() reverses the ORDER of elements.
#
# It does NOT sort the list.
#
# Example:
#
# [1, 2, 3, 4]
#
# becomes:
#
# [4, 3, 2, 1]
#
# Syntax:
#     list.reverse()
# ============================================================

z = [10, 1, 9, 80, 100, "Osama", 100]

z.reverse()

print(z)
# [100, 'Osama', 100, 80, 9, 1, 10]


# ============================================================
# sort() vs reverse()
# ============================================================
#
# sort()
# ------
# Sorts the elements according to their values.
#
# Example:
#
# numbers = [3, 1, 2]
# numbers.sort()
#
# Result:
# [1, 2, 3]
#
#
# reverse()
# ---------
# Simply reverses the current order.
#
# Example:
#
# numbers = [3, 1, 2]
# numbers.reverse()
#
# Result:
# [2, 1, 3]
# ============================================================


# ============================================================
# 6. More Useful List Methods
# ============================================================


# ------------------------------------------------------------
# clear()
# ------------------------------------------------------------
#
# Removes ALL elements from the list.
# ------------------------------------------------------------

numbers = [1, 2, 3, 4]

numbers.clear()

print(numbers)
# []


# ------------------------------------------------------------
# copy()
# ------------------------------------------------------------
#
# Creates a copy of a list.
# ------------------------------------------------------------

original = [1, 2, 3]

new_list = original.copy()

print(new_list)
# [1, 2, 3]


# ------------------------------------------------------------
# count()
# ------------------------------------------------------------
#
# Counts how many times a value appears in a list.
# ------------------------------------------------------------

numbers = [1, 2, 2, 2, 3, 4]

print(numbers.count(2))
# 3


# ------------------------------------------------------------
# index()
# ------------------------------------------------------------
#
# Returns the index of the FIRST occurrence of a value.
# ------------------------------------------------------------

names = ["Osama", "Ahmed", "Ali"]

print(names.index("Ahmed"))
# 1


# ------------------------------------------------------------
# insert()
# ------------------------------------------------------------
#
# Adds an item at a specific position.
#
# Syntax:
#     list.insert(index, value)
# ------------------------------------------------------------

names = ["Osama", "Ahmed", "Ali"]

names.insert(1, "Sayed")

print(names)
# ['Osama', 'Sayed', 'Ahmed', 'Ali']


# ------------------------------------------------------------
# pop()
# ------------------------------------------------------------
#
# Removes and RETURNS an item.
#
# Without an index:
#     removes the last item.
#
# With an index:
#     removes the item at that index.
# ------------------------------------------------------------

numbers = [10, 20, 30, 40]

last_item = numbers.pop()

print(last_item)
# 40

print(numbers)
# [10, 20, 30]


# Remove item at index 0

first_item = numbers.pop(0)

print(first_item)
# 10

print(numbers)
# [20, 30]


# ============================================================
#                   QUICK SUMMARY
# ============================================================
#
# append()
#     Add ONE item to the end.
#
# extend()
#     Add MULTIPLE items to the end.
#
# remove()
#     Remove the FIRST occurrence of a value.
#
# sort()
#     Sort the list.
#
# reverse()
#     Reverse the current order.
#
# clear()
#     Remove everything.
#
# copy()
#     Create a copy of the list.
#
# count()
#     Count how many times a value appears.
#
# index()
#     Find the index of a value.
#
# insert()
#     Add an item at a specific index.
#
# pop()
#     Remove and return an item.
#
# ============================================================


# ============================================================
#                    PRACTICE
# ============================================================
#
# Try to solve these exercises yourself.
#
# 1. Create a list containing:
#       "Ahmed", "Ali", "Osama"
#
# 2. Add "Sayed" using append().
#
# 3. Add these numbers using extend():
#       10, 20, 30
#
# 4. Remove "Ali".
#
# 5. Sort the numbers.
#
# 6. Reverse the list.
#
# 7. Count how many times "Ahmed" appears.
#
# 8. Insert "Mohamed" at index 1.
#
# 9. Remove the last item using pop().
#
# ============================================================