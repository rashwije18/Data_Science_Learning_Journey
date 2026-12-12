numbers = [5 , 4 , 1 , 7 , 3]

numbers.append(20) # to add number to end of this list
print(numbers)

numbers.insert(0 , 8) #0 is index and 8 is the value,we can add values to any posissions by using this
print(numbers)

numbers.remove(8)#to remove elements
print(numbers)

numbers.pop() #To remove last item of list
print(numbers)

#if we want to check wheather a specific vlue exixt or not?
print(5 in numbers) # The output should be True.because 5 is exists.

numbers.sort() # To assending order
numbers.reverse()#To dessending orderS
print(numbers)

numbers.clear()#To remove all the items
print(numbers)



