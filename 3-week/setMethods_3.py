# =============================
# Set Methods - Part 3
# =============================


# =============================
# 1. issuperset()
# =============================
# Checks if the first set contains ALL items
# of the second set.
#
# In other words:
# A is a superset of B if B is completely
# contained inside A.
#
# Syntax:
# set1.issuperset(set2)
#
# Example:
# {1, 2, 3, 4} contains {1, 2, 3}
# Therefore, A is a superset of B.

a = {1, 2, 3, 4}
b = {1, 2, 3}
c = {1, 2, 3, 4, 5}

print(a.issuperset(b))  # True
print(a.issuperset(c))  # False


print("=" * 50)  # Separator


# =============================
# 2. issubset()
# =============================
# Checks if ALL items of the first set
# exist inside the second set.
#
# In other words:
# A is a subset of B if A is completely
# contained inside B.
#
# Syntax:
# set1.issubset(set2)
#
# Example:
# {1, 2, 3, 4} is contained inside
# {1, 2, 3, 4, 5}
# Therefore, D is a subset of F.

d = {1, 2, 3, 4}
e = {1, 2, 3}
f = {1, 2, 3, 4, 5}

print(d.issubset(e))  # False
print(d.issubset(f))  # True


print("=" * 50)  # Separator


# =============================
# 3. isdisjoint()
# =============================
# Checks if two sets have NO items in common.
#
# Returns:
# True  -> No common items
# False -> At least one common item
#
# Syntax:
# set1.isdisjoint(set2)

g = {1, 2, 3, 4}
h = {1, 2, 3}
i = {10, 11, 12}

print(g.isdisjoint(h))  # False - common items exist
print(g.isdisjoint(i))  # True  - no common items


# Easy way to remember
# issuperset() → "Does A contain all of B?"
# issubset() → "Is A completely inside B?"
# isdisjoint() → "Do A and B have nothing in common?"
# A useful mental picture:
A = {1, 2, 3, 4}
B = {1, 2, 3}

# B is a subset of A
# A is a superset of B

a.issuperset(b)
b.issubset(a)

#both return True