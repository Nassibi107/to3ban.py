# ---------------------------
# -- Practical Slice Email --
# ---------------------------

theName = input('What\'s Your Name ?:\t').strip().capitalize().expandtabs(2)
theEmail = input('What\'s Your Email ?:\t').strip().expandtabs(2)

theUsername = theEmail[:theEmail.index("@")]
theWebsite = theEmail[theEmail.index("@") + 1:]

print(f"Hello {theName} Your Email Is {theEmail}")
print(f"Your Username Is {theUsername} \nYour Website Is {theWebsite}")

# email = "Osama@elzero.org"
# print(email[:email.index("@")])