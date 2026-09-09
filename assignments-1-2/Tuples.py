# Create a single-element tuple containing your name without using parentheses `()`. 
# Then, print the tuple's single element on the first line, 
# and print its type on the second line to verify that it is indeed a tuple.

name_tuple = "Ynassibi",  # Single-element tuple without parentheses
print(name_tuple[0])  # Print the single element
print(type(name_tuple))  # Print the type of the tuple

#[2] Create a tuple named `friends` containing three names.
# change the first name in the tuple to "Elzero" and print the updated tuple,
#  its type, and the number of elements it contains.
# get the length of the tuple using the `len()` function and print it.

friends = ("Osama", "Ahmed", "Sayed")

# Tuples are immutable, so we cannot change the first name directly.

friends = ("Elzero",) + friends[1:]  # Create a new tuple with the first name changed
print(friends)  
print(type(friends))  # Print the type of the tuple
print(f"{len(friends)} Elements")  # Print the number of elements in the tuple
# Needed Output

# ("Elzero", "Ahmed", "Sayed")
# <class 'tuple'>
# 3 Elements

#[3] Create two tuples named `nums` and `letters` containing three numbers and three letters, respectively.

nums = (1, 2, 3)
letters = ("A", "B", "C")
# Needed Output
# nums_and_letters_one = (1, 2, 3, "A", "B", "C")
# 6 Elements

nums_and_letters_one = nums + letters  # Concatenate the two tuples
print(nums_and_letters_one)  # Print the concatenated tuple
print(f"{len(nums_and_letters_one)} Elements")  # Print the number of elements in the concatenated


my_tuple = (1, 2, 3, 4)

# Needed Output
# 1
# 2
# 4

a, b , _,c = my_tuple; # Unpack the first, second, and fourth element
print(a)  # Print the first element
print(b)  # Print the second element
print(c)  # Print the fourth element


