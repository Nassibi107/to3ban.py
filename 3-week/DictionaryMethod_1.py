


user1 = {
    "name"  :"ynassibi",
    "action" : "software enginner Nodejs/AI" 
}
user2 = {
    "name"  :"ahemd",
    "action" : "software enginner JAVA/Augiler" 
}
user3 = {
    "name"  :"ossuma",
    "action" : "software enginner PHP" 
}

member = {
    0 : user1,
    1 : user2,
    2 : user3
}
print(member)
member[0]["name"] = "yassine nassibi"
print(member)
member.update({3:{"name":"ahmed nassibi","action":"software enginner JAVA/Augiler"}})
print(member)
member[3].update({"test" : "_-_!"})
print(member)

print('=' * 50)

main = member[0].copy()
deb = member[0];
member[0].update({"test" : "!_$_!"})
print(member[0])
print(main)
print(deb)

