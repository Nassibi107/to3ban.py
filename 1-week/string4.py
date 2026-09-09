# ============================================================
#                 PYTHON STRING METHODS
# ============================================================
#
# This file explains common Python string methods.
#
# Methods covered:
#
# 1. index()
# 2. find()
# 3. rjust()
# 4. ljust()
# 5. splitlines()
# 6. expandtabs()
# 7. istitle()
# 8. isspace()
# 9. islower()
# 10. isidentifier()
# 11. isalpha()
# 12. isalnum()
#
# ============================================================


# ------------------------------------------------------------
# 1. index() Function
# ------------------------------------------------------------
#
# index() searches for a character or substring
# and returns its index number.
#
# Syntax:
#
# string.index(substring, start, end)
#
# substring -> what you want to search for
# start     -> where searching starts (INCLUDED)
# end       -> where searching stops (NOT INCLUDED)
#
# IMPORTANT:
# If the substring is NOT found, index() raises an error.
#
# ------------------------------------------------------------

a = "I Love Python"

print(a.index("P"))
# Output: 7

print(a.index("P", 0, 10))
# Output: 7

# The following would cause an error because
# P is at index 7, but we only search indexes 0 to 4.
#
# print(a.index("P", 0, 5))
#
# Output:
# ValueError: substring not found


# ------------------------------------------------------------
# 2. find() Function
# ------------------------------------------------------------
#
# find() is very similar to index().
# It searches for a character or substring
# and returns its index number.
#
# Syntax:
#
# string.find(substring, start, end)
#
# substring -> what you are looking for
# start     -> where searching starts (INCLUDED)
# end       -> where searching stops (NOT INCLUDED)
#
# IMPORTANT:
# If the substring is NOT found, find() returns -1.
#
# ------------------------------------------------------------

b = "I Love Python"

print(b.find("P"))
# Output: 7

print(b.find("P", 0, 10))
# Output: 7

print(b.find("P", 0, 5))
# Output: -1


# ------------------------------------------------------------
# index() vs find()
# ------------------------------------------------------------
#
# Both search for a substring.
#
# If found:
#
# index() -> returns the index
# find()  -> returns the index
#
# If NOT found:
#
# index() -> ERROR
# find()  -> -1
#
# Example:
#
# a.index("Z")  -> ValueError
# a.find("Z")   -> -1
#
# ------------------------------------------------------------


# ------------------------------------------------------------
# 3. rjust() Function
# ------------------------------------------------------------
#
# rjust() means "right justify".
#
# It makes the string a specific width and
# adds characters to the LEFT side.
#
# Syntax:
#
# string.rjust(width, fillchar)
#
# width    -> total width of the new string
# fillchar -> character used for filling
#
# If fillchar is not provided, spaces are used.
#
# ------------------------------------------------------------

c = "Osama"

print(c.rjust(10))
# Output:
#      Osama

print(c.rjust(10, "#"))
# Output:
# #####Osama


# ------------------------------------------------------------
# 4. ljust() Function
# ------------------------------------------------------------
#
# ljust() means "left justify".
#
# It makes the string a specific width and
# adds characters to the RIGHT side.
#
# Syntax:
#
# string.ljust(width, fillchar)
#
# ------------------------------------------------------------

d = "Osama"

print(d.ljust(10))
# Output:
# Osama     

print(d.ljust(10, "#"))
# Output:
# Osama#####


# ------------------------------------------------------------
# rjust() vs ljust()
# ------------------------------------------------------------
#
# rjust() -> fills from the LEFT
#
# #####Osama
#
# ljust() -> fills from the RIGHT
#
# Osama#####
#
# Easy way to remember:
#
# rjust -> text moves to the RIGHT
# ljust -> text stays on the LEFT
#
# ------------------------------------------------------------


# ------------------------------------------------------------
# 5. splitlines() Function
# ------------------------------------------------------------
#
# splitlines() splits a string into a list of lines.
#
# It recognizes line breaks such as:
#
# \n
#
# ------------------------------------------------------------

e = """First Line
Second Line
Third Line"""

print(e.splitlines())

# Output:
# ['First Line', 'Second Line', 'Third Line']


f = "First Line\nSecond Line\nThird Line"

print(f.splitlines())

# Output:
# ['First Line', 'Second Line', 'Third Line']


# ------------------------------------------------------------
# 6. expandtabs() Function
# ------------------------------------------------------------
#
# \t represents a TAB.
#
# expandtabs() controls the size of the tab.
#
# Syntax:
#
# string.expandtabs(tabsize)
#
# ------------------------------------------------------------

g = "Hello\tWorld\tI\tLove\tPython"

print(g.expandtabs(2))

# Output:
# Hello World I Love Python
#
# Note:
# The exact number of spaces can depend on
# the current column position.
#
# expandtabs(2) means the tab size is 2.


# ------------------------------------------------------------
# 7. istitle() Function
# ------------------------------------------------------------
#
# istitle() checks whether a string is written
# in Title Case.
#
# Returns:
#
# True  -> if it is Title Case
# False -> if it is not
#
# ------------------------------------------------------------

one = "I Love Python And 3G"
two = "I Love Python And 3g"

print(one.istitle())
# Output: True

print(two.istitle())
# Output: False


# ------------------------------------------------------------
# 8. isspace() Function
# ------------------------------------------------------------
#
# isspace() checks whether ALL characters are whitespace.
#
# Examples of whitespace:
#
# " "
# "\t"
# "\n"
#
# An empty string "" returns False.
#
# ------------------------------------------------------------

three = " "
four = ""

print(three.isspace())
# Output: True

print(four.isspace())
# Output: False


# ------------------------------------------------------------
# 9. islower() Function
# ------------------------------------------------------------
#
# islower() checks whether all cased letters
# in the string are lowercase.
#
# Returns True or False.
#
# ------------------------------------------------------------

five = "i love python"
six = "I Love Python"

print(five.islower())
# Output: True

print(six.islower())
# Output: False


# ------------------------------------------------------------
# 10. isidentifier() Function
# ------------------------------------------------------------
#
# isidentifier() checks whether a string can be
# used as a valid Python identifier.
#
# An identifier can be:
#
# variable name
# function name
# class name
#
# Examples of valid identifiers:
#
# name
# user_name
# UserName
# user100
#
# Examples of invalid identifiers:
#
# 100user       -> cannot start with a number
# user-name     -> "-" is not allowed
# user name     -> spaces are not allowed
#
# ------------------------------------------------------------

seven = "osama_elzero"
eight = "OsamaElzero100"
nine = "Osama--Elzero100"

print(seven.isidentifier())
# Output: True

print(eight.isidentifier())
# Output: True

print(nine.isidentifier())
# Output: False


# ------------------------------------------------------------
# 11. isalpha() Function
# ------------------------------------------------------------
#
# isalpha() checks whether ALL characters are letters.
#
# Numbers are NOT allowed.
# Spaces are NOT allowed.
# Symbols are NOT allowed.
#
# ------------------------------------------------------------

x = "AaaaaBbbbbb"
y = "AaaaaBbbbbb111"

print(x.isalpha())
# Output: True

print(y.isalpha())
# Output: False


# ------------------------------------------------------------
# 12. isalnum() Function
# ------------------------------------------------------------
#
# isalnum() means:
#
# is + alphabet + number
#
# It returns True if the string contains ONLY:
#
# letters and/or numbers.
#
# Spaces and symbols are NOT allowed.
#
# ------------------------------------------------------------

u = "AaaaaBbbbbb"
z = "AaaaaBbbbbb111"

print(u.isalnum())
# Output: True

print(z.isalnum())
# Output: True


# ============================================================
#                    QUICK SUMMARY
# ============================================================
#
# index()
# -> Find position
# -> If not found: ERROR
#
# find()
# -> Find position
# -> If not found: -1
#
# rjust()
# -> Add characters to the LEFT
#
# ljust()
# -> Add characters to the RIGHT
#
# splitlines()
# -> Split string into lines
#
# expandtabs()
# -> Control TAB spacing
#
# istitle()
# -> Check Title Case
#
# isspace()
# -> Check whitespace only
#
# islower()
# -> Check lowercase
#
# isidentifier()
# -> Check valid Python identifier
#
# isalpha()
# -> Check letters only
#
# isalnum()
# -> Check letters + numbers
#
# ============================================================


# ============================================================
#                 VERY IMPORTANT RULE
# ============================================================
#
# When a Python method uses:
#
# start, end
#
# the usual string range rule is:
#
# start -> INCLUDED
# end   -> NOT INCLUDED
#
# Example:
#
# text.find("P", 0, 10)
#
# Python searches:
#
# 0, 1, 2, 3, 4, 5, 6, 7, 8, 9
#
# Index 10 is NOT included.
#
# ============================================================
