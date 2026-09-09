# =============================
# Set
# =============================
# A set is a collection of unique, unordered items.
#
# Set Rules:
# 1. Set items are enclosed in curly braces {}
# 2. Set items are unordered and not indexed
# 3. Set indexing and slicing cannot be used
# 4. Set items must be immutable (hashable)
#    - Allowed: Numbers, Strings, Tuples
#    - Not allowed: Lists, Dictionaries
# 5. Set items are unique
# =============================


# =============================
# 1. Unordered and Not Indexed
# =============================

my_set_one = {"Osama", "Ahmed", 100}

print(my_set_one)

# Sets do not support indexing
# print(my_set_one[0])


# =============================
# 2. Indexing and Slicing
# =============================

my_set_two = {1, 2, 3, 4, 5, 6}

# Sets do not support slicing
# print(my_set_two[0:3])


# =============================
# 3. Immutable (Hashable) Items
# =============================

# Lists are mutable, so they cannot be stored in a set
# my_set_three = {"Osama", 100, 100.5, True, [1, 2, 3]}
# TypeError: unhashable type: 'list'

# Tuples are immutable, so they can be stored in a set
my_set_three = {"Osama", 100, 100.5, True, (1, 2, 3)}

print(my_set_three)


# =============================
# 4. Unique Items
# =============================

# Duplicate items are automatically removed
my_set_four = {1, 2, "Osama", "One", "Osama", 1}

print(my_set_four)