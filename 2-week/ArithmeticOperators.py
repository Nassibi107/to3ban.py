# ============================================
#          PYTHON ARITHMETIC OPERATORS
# ============================================

# Arithmetic operators are used to perform
# mathematical operations in Python.
#
# Python provides these main arithmetic operators:
#
# [+]   Addition
# [-]   Subtraction
# [*]   Multiplication
# [/]   Division
# [%]   Modulus
# [**]  Exponent
# [//]  Floor Division


# ============================================
# 1. ADDITION (+)
# ============================================

# The + operator adds two numbers together.

print(10 + 30)       # 40
print(-10 + 20)      # 10
print(1 + 2.66)      # 3.66
print(1.2 + 1.2)     # 2.4

# Example:
#
# 10 + 30
#  ^    ^
#  |    |
# number number
#
# Result = 40


# ============================================
# 2. SUBTRACTION (-)
# ============================================

# The - operator subtracts one number
# from another.

print(60 - 30)       # 30
print(-30 - 20)      # -50
print(-30 - -20)     # -10
print(5.66 - 3.44)   # 2.22

# Important:
#
# -30 - -20
#
# The two minus signs become:
#
# -30 + 20
#
# Result = -10


# ============================================
# 3. MULTIPLICATION (*)
# ============================================

# The * operator multiplies numbers.

print(10 * 3)        # 30

# Python follows mathematical operator precedence.
#
# Multiplication is performed before addition.

print(5 + 10 * 100)  # 1005

# First:
# 10 * 100 = 1000
#
# Then:
# 5 + 1000 = 1005


# Parentheses can change the order.

print((5 + 10) * 100)  # 1500

# First:
# 5 + 10 = 15
#
# Then:
# 15 * 100 = 1500


# ============================================
# 4. DIVISION (/)
# ============================================

# The / operator performs normal division.
#
# IMPORTANT:
# In Python, / always returns a float.

print(100 / 20)       # 5.0
print(10 / 2)         # 5.0
print(7 / 2)          # 3.5

# Even when the result is a whole number,
# Python returns a float.
#
# 100 / 20 = 5.0
# NOT 5


# --------------------------------------------
# Converting Division Result to Integer
# --------------------------------------------

print(int(100 / 20))  # 5

# int() removes the decimal part.
#
# 5.0 -> 5


# ============================================
# 5. MODULUS (%)
# ============================================

# The % operator returns the REMAINDER
# after division.

print(8 % 2)          # 0
print(9 % 2)          # 1
print(20 % 5)         # 0
print(22 % 5)         # 2


# Let's understand:

# 8 / 2
# Quotient  = 4
# Remainder = 0
#
# Therefore:
# 8 % 2 = 0


# 9 / 2
# Quotient  = 4
# Remainder = 1
#
# Therefore:
# 9 % 2 = 1


# 22 / 5
# Quotient  = 4
# Remainder = 2
#
# Therefore:
# 22 % 5 = 2


# --------------------------------------------
# Real-world example
# --------------------------------------------

# We can use % to check if a number is even.

print(10 % 2)  # 0 -> Even
print(11 % 2)  # 1 -> Odd


# ============================================
# 6. EXPONENT (**)
# ============================================

# The ** operator is used for powers.

print(2 ** 5)         # 32

# This means:
#
# 2 ** 5
#
# = 2 × 2 × 2 × 2 × 2
# = 32


# The same calculation without **:

print(2 * 2 * 2 * 2 * 2)  # 32


print(5 ** 4)         # 625

# 5 ** 4 means:
#
# 5 × 5 × 5 × 5
# = 625

print(5 * 5 * 5 * 5)  # 625


# More examples:

print(2 ** 3)         # 8
print(3 ** 2)         # 9
print(10 ** 2)        # 100
print(10 ** 3)        # 1000


# ============================================
# 7. FLOOR DIVISION (//)
# ============================================

# The // operator performs division and
# returns the floor of the result.
#
# For positive numbers, you can think of it
# as removing the decimal part.

print(100 // 20)      # 5
print(119 // 20)      # 5
print(120 // 20)      # 6
print(140 // 20)      # 7
print(142 // 20)      # 7


# Let's understand:

# 100 / 20 = 5
# 100 // 20 = 5


# 119 / 20 = 5.95
# 119 // 20 = 5


# 120 / 20 = 6
# 120 // 20 = 6


# 142 / 20 = 7.1
# 142 // 20 = 7


# --------------------------------------------
# / vs //
# --------------------------------------------

print(119 / 20)      # 5.95
print(119 // 20)     # 5

# /  -> Normal division
# // -> Floor division


# ============================================
#        OPERATOR PRECEDENCE
# ============================================

# When multiple operators are used together,
# Python follows an order of operations.

print(5 + 10 * 100)      # 1005

# Multiplication happens first:
#
# 10 * 100 = 1000
# 5 + 1000 = 1005


# Parentheses have higher priority.

print((5 + 10) * 100)    # 1500

# Parentheses first:
#
# 5 + 10 = 15
# 15 * 100 = 1500


# A simple order to remember:
#
# 1. ()
# 2. **
# 3. *, /, //, %
# 4. +, -
#
# When operators have the same priority,
# Python generally evaluates them from left
# to right.


# ============================================
#             QUICK SUMMARY
# ============================================

# +   Addition
#     10 + 5 = 15
#
# -   Subtraction
#     10 - 5 = 5
#
# *   Multiplication
#     10 * 5 = 50
#
# /   Division
#     10 / 5 = 2.0
#
# %   Modulus / Remainder
#     10 % 3 = 1
#
# **  Exponent / Power
#     2 ** 3 = 8
#
# //  Floor Division
#     10 // 3 = 3


# ============================================
#              PRACTICE
# ============================================

# Try to predict the output before running:

print(20 + 5)
print(20 - 5)
print(20 * 5)
print(20 / 5)
print(20 % 5)
print(2 ** 4)
print(20 // 6)

# More practice:

print(10 + 5 * 2)
print((10 + 5) * 2)

print(17 % 3)
print(17 // 3)

print(3 ** 3)