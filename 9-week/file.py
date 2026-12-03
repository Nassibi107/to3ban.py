# -------------------
# -- File Handling --
# -------------------
# "a" Append  Open File For Appending Values, Create File If Not Exists
# "r" Read    [Default Value] Open File For Read and Give Error If File is Not Exists
# "w" Write   Open File For Writing, Create File If Not Exists
# "x" Create  Create File, Give Error If File Exists
# --------------------------------------------------

import os

print(os.path.dirname(os.path.abspath(__file__)))

os.chdir(os.path.dirname(os.path.abspath(__file__)))


print(os.getcwd())
print(os.path.abspath(__file__))

skills = ["HTML", "CSS", "JavaScript", "Python", "PHP"]
file = open("test.txt", "w")
file.write("\n".join(skills))
file.close()
file = open("test.txt", "r")
print(file.seek(6))
print(file.readline())
print(file.tell())
file.close()



# Python File Handling – Cheat Sheet
# Method

# Meaning

# read()

# Reads the entire file or specified characters

# readline()

# Reads one line or specified characters

# readlines()

# Reads all lines into a list

# write()

# Writes a string into a file

# writelines()

# Writes multiple strings into a file

# tell()

# Returns the current pointer position

# seek()

# Moves the file pointer

# truncate()

# Changes the file size (cuts content when reducing it)

# File opening modes
# Mode

# Meaning

# "r"

# Read

# "w"

# Write / overwrite

# "a"

# Append

# "x"

# Create a new file

# "r+"

# Read and write

# "w+"

# Read and write / overwrite

# "a+"

# Read and append

# Important notes
# \n = New line.

# readline(3) = Reads up to 3 characters in text mode.

# write() and writelines() do not add new lines automatically.

# seek(0) = Return to the beginning.

# truncate(5) = Reduce the file to 5 bytes.

# with open() automatically closes the file.

# Remember:

# Read = Get information.

# Write = Add information.

# Tell = Know position.

# Seek = Move position.

# Truncate = Cut file content.


