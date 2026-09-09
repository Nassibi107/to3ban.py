

# Create a list containing the names of your friends, with at least five names included. 
# In the first and second lines, print the name of the first friend in the list using two different methods; 
# then, in the third and fourth lines,
# print the name of the last friend in the list using two different methods.
friends = ["Osama", "Ahmed", "Sayed", "Ali", "Mahmoud"]


# Needed Output
# "Osama" => Method One
# "Osama" => Method Two
# "Mahmoud" => Method One
# "Mahmoud" => Method Two

print(friends[0])
print(friends[-5])
print(friends[-1])
print(friends[4])


# From the previous list, print the names at odd-numbered positions on the first line,
# and print the names at even-numbered positions on the second line.

print(friends[0::2])
print(friends[1::2])

print(friends)
# Needed Output
# ["Osama", "Ahmed", "Sayed", "Elzero", "Elzero"]
friends = ["Osama", "Ahmed", "Sayed", "Ali", "Mahmoud"]

friends[-2:] = ["elzero".capitalize() , "elzero".capitalize() ]

print(friends)

friends = ["Osama", "Ahmed", "Sayed"]

# Needed Output
# ["Nasser", "Osama", "Ahmed", "Sayed"]
# ["Nasser", "Osama", "Ahmed", "Sayed", "Salem"]

friends = ["Nasser", "Osama", "Ahmed", "Sayed", "Salem"]

friends.remove("Nasser")
friends.remove("Osama")
print(friends)
friends.pop(-1)
print(friends)
# Needed Output
# ["Ahmed", "Sayed", "Salem"]
# ["Ahmed", "Sayed"]

friends = ["Ahmed", "Sayed"]
employees = ["Samah", "Eman"]
school = ["Ramy", "Shady"]

friends.extend(employees)
friends.extend(school)

print(friends)
# Needed Output
# ["Ahmed", "Sayed", "Samah", "Eman", "Ramy", "Shady"]

friends = ["Ahmed", "Sayed", "Samah", "Eman", "Ramy", "Shady"]

sorted_friends = sorted(friends)
print(sorted_friends)
sorted_friends.reverse()
print(sorted_friends)


# Needed Output
# ['Ahmed', 'Eman', 'Ramy', 'Samah', 'Sayed', 'Shady']
# ['Shady', 'Sayed', 'Samah', 'Ramy', 'Eman', 'Ahmed']

friends = ["Ahmed", "Sayed", "Samah", "Eman", "Ramy", "Shady"]

print(len(friends))

# Needed Output
# 6

technologies = ["Html", "CSS", "JS", "Python", ["Django", "Flask", "Web"]]
# Create a list of popular programming languages ​​containing a nested list of popular frameworks. Then, 
# print the name of the first framework in the nested list on the first line, 
# and the name of the last framework in the nested list on the second line—keeping in 
# that the nested list may grow in size but always remains the final element of the main list.


print(technologies[-1][0])
print(technologies[-1][-1])
# Needed Output
# Django
# Web