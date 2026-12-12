weight = input("Enter the weight :")
lk = input("L(bs) or (K)g :")
weight = float(weight)

if lk.upper() == "K":
    new_weight = weight * 2.2
    print(new_weight)

elif lk.upper() == "L":
    new_weight = weight / 2.2 
    print(new_weight)

else:
    print("Please Enter L or K!!!.This is invalid input ")