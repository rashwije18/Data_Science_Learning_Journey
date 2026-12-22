import numpy as np

array = np.array([
        [1 ,2 ,3 ,4],
        [5 , 6 ,7, 8],
        [9 ,10 ,11, 12],
        [13, 14, 15, 16]

])

#This is 2D array

print(array[0]) #display only 1st row
print(array[0][1]) # item in 1st row and 2nd col

#array[start : end : step]

print(array[0 : 4 : 2]) #print from 1st row to 3rd row by 2
print(array[::2]) #Same

print(array[::-1]) #from 4th row to 1st row
print(array[:,0:2]) #print column items 1st to 3rd in all rows

#ACCESS TO COLUMS

print(array[: , 0]) #for print 1st colomn items in all the rows

print(array[: , -1]) #For print last column items in all the rows

print(array[2,2]) #This is same for array[2][2]

print(array[1 , :])
print(array[0 , 0:3]) #Col values from 1 to 3 in 1st row 
print(array[0 , 0:4:2]) #Col values from 1 to 4 in 1st row by 2 
print(array[0,::2]) #SAME

print(array[:,::2]) #all the colum values(::) by 2 in all rows(:)
print(array[:,::-2])

print(array[0:3,0:2])
print(array[0:3 , 2:4]) 



