username = input("Enter username: ")
length = len(username)
s = username.count(' ')
x = not username.isdigit()

if length > 12 and s == 0 and x:
    print("valid username")
else:
    print("invalid username")