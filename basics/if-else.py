name = input("Enter your name: ")
print("Hello, " + name + "!")
print("Welcome to the program.")
if name == "Aliza":
    print("You have a special name!")
else:
    print("Nice to meet you, " + name + ".")
    online = input("Are you online? (yes/no): ")
 
if online:
    print("You are online.")
else:
    print("You are offline.")


    age = int(input("Enter your age: "))

    if age >= 18:
        print('you r signed up!')
    elif age < 0:
        print("you havent even born yet")
    else:
        print("you r a minor")
        
t = True
israining = False
if t<0 or israining or age<18:
    print("stay home")

    if t>28 and not israining:
        print("go to the beach")

        num= 6
    iseven= "yes" if num%2==0 else "no"
    a=3
    b=4
    max= a if a>b else b
    min= a if a<b else b