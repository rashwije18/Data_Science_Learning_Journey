#This program for remove duplicate items in lists

numbers = [1 , 3 , 4 , 1 , 4 , 6 , 8 ,3]
unique  = [] 

for number in numbers:
    if number not in unique:
        unique.append(number)

print(unique)
