
# learning about python libraries. 
# numpy


import numpy as np


array = np.array([1,1,1,1,1,1])
li = [1,1,1,1,1]

print(li)
print("1-dimensional array : ")
print(array)



matrix = np.array([[1,2,3],
                   [4,5,3],
                   [7,8,9]])
print("n-dimensional array :")
print(matrix)

print("total dimensions : ", matrix.ndim)
print("shape (row, col) : ", matrix.shape)
print("total number of elements : ", matrix.size)
print("type of elements : ", matrix.dtype)


# utility methods

zero_matrix = np.zeros((3,5))
print("create an empty (with zeroes) matrix of a specific size : ",  zero_matrix)

one_matrix = np.ones((3,5))
print("create an empty (with ones) matrix of a specific size : ",  one_matrix)


arrg = np.arange(1,14)
print("elements ascending ", arrg)

gap = np.linspace(1,10, 10)

print("elements arranged with steps : ", gap)

# scalar operations can be performed on each element of matrix just like traditional math 3[9] (python np representation : [9] * 3) = [27]
print("adding a scalar to matrix : ", matrix + 4)

# aggregation functions

print("sum of all elements : ", matrix.sum())


# axis operations on matrix
print(matrix.mean(axis=0)) # column wise operation
print(matrix.mean(axis=1)) # row wise operation