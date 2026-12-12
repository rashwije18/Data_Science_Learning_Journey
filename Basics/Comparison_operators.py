name = input("Whats Your Name: ")

if len(name) < 3:
    print("Name must have at least 3 charactors!!!")

elif len(name) > 50:
    print("Name can be maximum of 50 Charactors!!!")

else:
    print("Name Looks Good!!!")