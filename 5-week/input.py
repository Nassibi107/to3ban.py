# ----------------
# -- User Input --
# ----------------

fName = input('What\'s Is Your nick Name? :\t')
age = input('how old are you? :\t')
contry = input('where do you live :\t')

fName = fName.strip().capitalize()
age = age.strip().capitalize()
contry = contry.strip().capitalize()

print(f"Hello {fName} your age is {age} from {contry} Happy To See You.")

