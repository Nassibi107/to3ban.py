

mylist = [1,2,3,4,5,6,7,8,9,10]
myRange = range(1, 11)


for number in myRange:

  print(number)


print("_" * 40)
for num in mylist :
    if num % 2 == 0 :
        print(f"{num} is even")
    else :
        print(f"{num} is odd")

print("_" * 40)
str = "ynassibi"
for char in str :
    if str.index(char) == 0 :
        print(f"{char.upper()}")
    else :
        print(f"{char.lower()}")
print("_" * 40)



mySkills = {
  "Html": "90%",
  "Css": "60%",
  "PHP": "70%",
  "JS": "80%",
  "Python": "90%",
  "MySQL": "60%"
}

for skill in mySkills :
    print(f"{skill}: {mySkills[skill]}");

print("_" * 40)
# Dictionary

peoples = {
  "Osama": {
    "Html": "70%",
    "Css": "80%",
    "Js": "70%"
  },
  "Ahmed": {
    "Html": "90%",
    "Css": "80%",
    "Js": "90%"
  },
  "Sayed": {
    "Html": "70%",
    "Css": "60%",
    "Js": "90%"
  }
}

for name in peoples :
    print(f"{name} :")
    for skill in peoples[name] :
        print(f"{skill} => {peoples[name][skill]}")

print("_" * 40)

for x in range(1, 20) :
    if x % 2 == 0  :
        continue
    print(x)
print("_" * 40)
mySkills = {
  "HTML": "80%",
  "CSS": "90%",
  "JS": "70%",
  "PHP": "80%"
}

print(mySkills.items())

for skill, value in mySkills.items() :
    print(f"{skill} => {value}")


print("_" * 40)
myUltimateSkills = {
  "HTML": {
    "Main": "80%",
    "Pugjs": "80%"
  },
  "CSS": {
    "Main": "90%",
    "Sass": "70%"
  }
}


print(myUltimateSkills.items()) 
print("_" * 40)

for skill, value in myUltimateSkills.items() :
    print(f"{skill} => {value}")
    for skill2, value2 in value.items() :
        print(f"{skill2} => {value2}")