

# ---------------------------
# -- Dictionary --
# ----------------
# [1] Dict Items Are Enclosed in Curly Braces
# [2] Dict Items Are Contains Key : Value
# [3] Dict Key Need To Be Immutable => (Number, String, Tuple) List Not Allowed
# [4] Dict Value Can Have Any Data Types
# [5] Dict Key Need To Be Unique
# [6] Dict Is Not Ordered You Access Its Element With Key
# ----------------------------


user = {
    "name" : "ynassibi",
    "age" : 25 ,
    "country" : "Morroco",
    "skills" : ["AI" , "LLMS" ,"RAG"]
}

print(user)
print(user['country'])
print(user['skills'][1])

print(user.keys())
print(user.values())

print("=" * 40)
# 2d Dictionary 

d2 = {
    1 : {
        1 : "1"
    },
    2 : {
         1 : "1",
         2 : "2"
    },
    3 : {
         1 : "1",
         2 : "2",
         3 : "3"
    }
}

print(d2.keys())
print(d2.values())

print(d2[1][1])
print(d2[3][3])

print("=" * 40)
print("len :")

print(len(user))
print(len(d2))
print(len(d2[2]))

print("=" * 40)

d2User = {
    "user" : user,
    "d2" : d2
}
print(d2User) 
print(d2User.keys())
print(d2User.values())

print(d2User["user"])
print(d2User["d2"])
print(d2User["d2"][1])
print(d2User["d2"][3][1])

print("=" * 40)