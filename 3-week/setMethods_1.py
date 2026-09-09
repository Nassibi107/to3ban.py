# =============================
# Set Methods
# =============================


# =============================
# 1. clear()
# =============================
# Removes all items from the set.

a = {1, 2, 3}

a.clear()

print(a)  # set()


# =============================
# 2. union()
# =============================
# Returns a new set containing all unique items
# from the sets.

b = {"One", "Two", "Three"}
c = {"1", "2", "3"}
x = {"Zero", "Cool"}

# Using the | operator
print(b | c)

# Using the union() method
print(b.union(c, x))


# =============================
# 3. add()
# =============================
# Adds one item to the set.

d = {1, 2, 3, 4}

d.add(5)
d.add(6)

print(d)


# =============================
# 4. copy()
# =============================
# Creates a shallow copy of the set.
# Changes to the original set do not affect the copy.

e = {1, 2, 3, 4}

f = e.copy()

print(e)
print(f)

e.add(6)

print(e)
print(f)


# =============================
# 5. remove()
# =============================
# Removes a specific item from the set.
# Raises a KeyError if the item does not exist.

g = {1, 2, 3, 4}

g.remove(1)

# g.remove(7)  # KeyError: 7

print(g)


# =============================
# 6. discard()
# =============================
# Removes a specific item from the set.
# Does NOT raise an error if the item does not exist.

h = {1, 2, 3, 4}

h.discard(1)
h.discard(7)  # No error

print(h)


# =============================
# 7. pop()
# =============================
# Removes and returns an arbitrary item from the set.
# Sets are unordered, so you cannot predict which item
# will be removed.

i = {"A", True, 1, 2, 3, 4, 5}

print(i.pop())
print(i)


# =============================
# 8. update()
# =============================
# Adds items from another iterable to the set.
# Duplicate items are ignored.

j = {1, 2, 3}
k = {1, "A", "B", 2}

j.update(["Html", "Css"])
j.update(k)

print(j)
# is also useful for teaching another set rule: True and 1 are considered equal in a set, 
# so you won't have both as separate elements.

yn= {"1", 1 , True , 0 , False}

print(yn)