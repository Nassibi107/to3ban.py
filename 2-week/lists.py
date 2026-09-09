# ============================================================
#                    PYTHON LISTS
# ============================================================
#
# A list is a collection of items.
#
# Main characteristics:
# 1. Lists use square brackets []
# 2. Lists are ordered
# 3. Lists are mutable (can be changed)
# 4. Lists can contain duplicate values
# 5. Lists can contain different data types
#
# ============================================================


# ------------------------------------------------------------
# 1. CREATE A LIST
# ------------------------------------------------------------

myAwesomeList = ["One", "Two", "One", 1, 100.5, True]

print(myAwesomeList)


# List indexes:
#
# Positive Index:
#
#        0       1       2      3      4      5
#        ↓       ↓       ↓      ↓      ↓      ↓
#      "One"   "Two"   "One"    1    100.5   True
#
# Negative Index:
#
#       -6      -5      -4     -3     -2      -1
#        ↓       ↓       ↓      ↓      ↓       ↓
#      "One"   "Two"   "One"    1    100.5   True


# ------------------------------------------------------------
# 2. ACCESS ITEMS
# ------------------------------------------------------------

# Access the item at index 1
print(myAwesomeList[1])
# Output: Two


# Access the last item
print(myAwesomeList[-1])
# Output: True


# Access the item at index -3
print(myAwesomeList[-3])
# Output: 1


# ------------------------------------------------------------
# 3. LIST SLICING
# ------------------------------------------------------------
#
# Syntax:
#
# list[start:stop]
#
# start = included
# stop  = NOT included
#
# ------------------------------------------------------------

print(myAwesomeList[1:4])
# Output:
# ['Two', 'One', 1]
#
# Indexes used:
# 1, 2, 3
#
# Index 4 is NOT included.


# From the beginning to index 3
print(myAwesomeList[:4])
# Output:
# ['One', 'Two', 'One', 1]


# From index 1 to the end
print(myAwesomeList[1:])
# Output:
# ['Two', 'One', 1, 100.5, True]


# ------------------------------------------------------------
# 4. SLICING WITH STEP
# ------------------------------------------------------------
#
# Syntax:
#
# list[start:stop:step]
#
# ------------------------------------------------------------

# Step = 1
# Take every item
print(myAwesomeList[::1])
# Output:
# ['One', 'Two', 'One', 1, 100.5, True]


# Step = 2
# Take every second item
print(myAwesomeList[::2])
# Output:
# ['One', 'One', 100.5]
#
# Indexes:
# 0 → 2 → 4


# ------------------------------------------------------------
# 5. MODIFY ONE ITEM
# ------------------------------------------------------------
#
# Lists are mutable.
# This means we can change their values.
# ------------------------------------------------------------

# Change item at index 1
# myAwesomeList[1] = 2

# Change the last item
# myAwesomeList[-1] = False


# ------------------------------------------------------------
# 6. MODIFY MULTIPLE ITEMS
# ------------------------------------------------------------

myAwesomeList[0:3] = ["A"]

print(myAwesomeList)

# Original:
# ['One', 'Two', 'One', 1, 100.5, True]
#
# 0:3 means:
# ['One', 'Two', 'One']
#
# They are replaced with:
# ['A']
#
# Result:
# ['A', 1, 100.5, True]


# ============================================================
#                    QUICK REFERENCE
# ============================================================
#
# Create:
# myList = ["A", "B", "C"]
#
# Access:
# myList[0]
#
# Last item:
# myList[-1]
#
# Slice:
# myList[1:3]
#
# From beginning:
# myList[:3]
#
# From index to end:
# myList[1:]
#
# Step:
# myList[::2]
#
# Change one item:
# myList[0] = "New"
#
# Change multiple items:
# myList[0:2] = ["A", "B"]
#
# ============================================================