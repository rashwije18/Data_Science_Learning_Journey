import numpy as np

#1D Array
array = np.array(['A','B','C'])  #This is a structure of one dimentional array
print(array.ndim) #cheak whether how many dimentions in array

#2D Array
array2 = np.array([
    ['A','B','C'],
    ['D','E','F'],
    ['G','H','I']
])

print(array2.ndim)
print(array2)

#3D Array
array3 = np.array([
    [['A','B','C'] , ['D','E','F'] , ['G','H','I']],
    [['J','K','L'],['M','N','O'],['P','Q','R']],
    [['S','T','U'],['V','W','X'],['Y','Z','I']]
])


print(array3)
print(array3.ndim)


