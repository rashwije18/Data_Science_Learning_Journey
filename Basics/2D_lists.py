# if we want to create this type of matrix
"""1 2 3
   4 5 6 
   7 8 9""" 

matrix = [
    [1 , 2 , 3], #row index of 0 , column indexes are same like rows 0,1,2
    [4 , 5 , 6], #row index of 1
    [7 , 8 , 9] #row index of 2
]

#To access elements inside the matrix

print(matrix[0][1])


#to print all the elements in matrix
for row in matrix:
    for col in row:
        print(col)
