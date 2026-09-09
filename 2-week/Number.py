# ============================================
#             PYTHON NUMBERS
# ============================================

# Python has three main types of numbers:
#
# 1. Integer  -> int
# 2. Float    -> float
# 3. Complex  -> complex


# --------------------------------------------
# 1. INTEGER (int)
# --------------------------------------------

# An integer is a whole number.
# It can be positive, negative, or zero.
#
# Examples:
# 1, 100, 10, -10, -110, 0

print(type(1))
print(type(100))
print(type(10))
print(type(-10))
print(type(-110))
print(type(0))

# Output:
# <class 'int'>


# --------------------------------------------
# 2. FLOAT (float)
# --------------------------------------------

# A float is a number that contains a decimal point.
#
# Examples:
# 1.5, 100.99, -10.99, 0.99

print(type(1.500))
print(type(100.99))
print(type(-10.99))
print(type(0.99))
print(type(-0.99))

# Output:
# <class 'float'>


# --------------------------------------------
# 3. COMPLEX (complex)
# --------------------------------------------

# A complex number has two parts:
#
# Real Part + Imaginary Part
#
# In Python, we use "j" for the imaginary part.
#
# Example:
# 5 + 6j
#
# Real Part      = 5
# Imaginary Part = 6

myComplexNumber = 5 + 6j

print(type(myComplexNumber))

print("Real Part Is: {}".format(myComplexNumber.real))
print("Imaginary Part Is: {}".format(myComplexNumber.imag))

# Output:
# <class 'complex'>
# Real Part Is: 5.0
# Imaginary Part Is: 6.0


# ============================================
#        CONVERTING BETWEEN NUMBER TYPES
# ============================================

# Python allows us to convert numbers from
# one type to another.
#
# int()     -> converts to Integer
# float()   -> converts to Float
# complex() -> converts to Complex


# --------------------------------------------
# Integer -> Float
# --------------------------------------------

number = 100

print(number)
print(float(number))

# Output:
# 100
# 100.0


# --------------------------------------------
# Integer -> Complex
# --------------------------------------------

print(complex(100))

# Output:
# (100+0j)


# --------------------------------------------
# Float -> Integer
# --------------------------------------------

number = 10.50

print(number)
print(int(number))

# IMPORTANT:
# int() removes the decimal part.
#
# 10.50 -> 10
# 10.99 -> 10
#
# It does NOT round the number.

print(int(10.99))

# Output:
# 10


# --------------------------------------------
# Float -> Complex
# --------------------------------------------

print(complex(10.50))

# Output:
# (10.5+0j)


# ============================================
#          COMPLEX NUMBER CONVERSION
# ============================================

# A complex number cannot be directly converted
# to int() or float().
#
# Example:

myComplexNumber = 10 + 9j

print(myComplexNumber)

# This will cause an ERROR:
#
# print(int(myComplexNumber))
#
# TypeError: int() argument must be a string,
# a bytes-like object or a real number,
# not 'complex'


# ============================================
#              QUICK SUMMARY
# ============================================

# int
# ----
# Whole numbers
#
# Examples:
# 10
# -5
# 0
#
#
# float
# -----
# Decimal numbers
#
# Examples:
# 10.5
# -3.14
# 0.99
#
#
# complex
# -------
# Numbers with real and imaginary parts
#
# Examples:
# 5 + 6j
# 10 + 9j


# ============================================
#             CONVERSION SUMMARY
# ============================================

# int -> float       YES
# int -> complex     YES
#
# float -> int       YES
# float -> complex   YES
#
# complex -> int     NO
# complex -> float   NO
#
# A complex number can be converted to complex
# because it is already a complex number.


# ============================================
#              PRACTICE
# ============================================

# Try to predict the output before running:

print(type(50))
print(type(50.5))
print(type(5 + 2j))

print(float(50))
print(complex(50))

print(int(25.99))
print(complex(25.99))

# Try these yourself:
#
# print(int(7.8))
# print(float(20))
# print(complex(15))
# print((3 + 4j).real)
# print((3 + 4j).imag)
