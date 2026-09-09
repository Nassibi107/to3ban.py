# [1]
# Create three variables representing your name, age, and country. 
# Then, print the following message by concatenating these variables with the specified symbols and words to produce the exact final message; 
# ensure the message is displayed exactly as shown,
# maintaining the same symbols, order, and spacing.
# ===> # "Hello 'Osama', How You Doing \ """ Your Age Is "38"" + And Your Country Is: Egypt


name = "Osama"
age = 38
country = "Egypt"

print('"Hello \'{:s}\', How You Doing \\ """ Your Age Is "{:d}"" + And Your Country Is: {:s}'.format(name, age, country))

# [2]
# Print the same message as before, exactly as it is,
# but spread across multiple lines; observe the required output.
# output : 
# "Hello 'Osama', How You Doing \
# """ Your Age Is "38"" +
# And Your Country Is: Egypt

out = '''
"Hello \'{:s}\', How You Doing \\ 
""" Your Age Is "{:d}"" + 
And Your Country Is: {:s}
'''

print(out.format(name, age, country))

# [3]
# Create a variable named `name` and assign it the value "Elzero". 
# Then, using indexing and slicing, retrieve the second character for the first line, 
# the third character for the second line, and the last character for the third line. 
# You must retrieve the characters dynamically so that the code works even if the word changes; refer to the example to see the expected output.
name = "Elzero"
print(name[1])  # Second character
print(name[2])  # Third character
print(name[-1]) # Last character

#[4]
# We will build upon the previous concepts, but this time we will extract multiple characters rather than just one. 
# You need to write the code to produce the result shown in the following example.
# Needed Output
# "lze"
# "Ezr"
# "rzE"

print(name[1:4:1])
print(name[::2])
print(name[-2::-2])

# Remove the extra characters from the word, 
# leaving only the word itself,
# look at the example to see the idea.
# Needed Output
# Elzero

name = "#@#@Elzero#@#@"

print(name.strip("#@"))

# Create a variable of type `String` and assign it any number you wish. 
# Then, pad the value with leading zeros so that the total length is 4 digits; 
# for example, 20 becomes `0020`, 199 becomes `0199`, and 1200 remains `1200`. 
# Refer to the following example for the desired output.

num = "9"
num1 = "15"
num2 = "130"
num3 = "950"
num4 = "1500"

# Needed Output
# 0009
# 0015
# 0130
# 0950
# 1500

print(num.zfill(4))
print(num1.zfill(4))
print(num2.zfill(4))
print(num3.zfill(4))
print(num4.zfill(4))

# Place an @ symbol before any given string, 
# provided it does not exceed 20 characters; see the example to understand the concept.

name_one = "Osama"
name_two = "Osama_Elzero"

# Needed Output
# @@@@@@@@@@@@@@@Osama
# @@@@@@@@Osama_Elzero

print(name_one.rjust(20, "@"))
print(name_two.rjust(20, "@"))  

# Convert uppercase letters to lowercase and vice versa,
# look at the example to see the idea.

name_one = "OSamA"
name_two = "osaMA"

# Needed Output
# osAMa
# OSAma
print(name_one.swapcase())
print(name_two.swapcase())

# Count how many times the word "Love" appears in the given string; refer to the example to understand.
msg = "I Love Python And Although Love Elzero Web School"

# Needed Output
# 2
print(msg.count("Love",0, len(msg)))

# Replace the term "<3" with the word "Love" exactly once in the sentence provided to you. See the example.
msg = "I <3 Python And Although <3 Elzero Web School"

# Needed Output
# I Love Python And Although <3 Elzero Web School

print(msg.replace("<3", "Love", 1))
# Replace the world "< 3" with the word "Love" in the sentence provided to you. See the example.

# Needed Output
# I Love Python And Although Love Elzero Web School

print(msg.replace("<3", "Love"))

# Create three variables containing your name, age, and country. 
# Ensure that the age is an integer rather than a string,
#  and print the following message using the new f-string formatting method (f""). Refer to the example.

# Needed Output Using f""
# My Name Is Osama, And My Age Is 38, And My Country Is Egypt

name = "ynassibi"
age = 38
country = "Morocco"

print(f"My Name Is {name.capitalize()}, And My Age Is {age}, And My Country Is {country.upper()}")