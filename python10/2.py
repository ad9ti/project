#Create numpy array of (3,3) dimension. Now find sum of all rows & columns individually. Also find 2nd maximum element in the array. 
import numpy as np

arr = np.array([[1, 2, 3],
                [4, 5, 6],
                [7, 8, 9]])

print("Array:\n", arr)

print("Row wise sum:   ", np.sum(arr, axis=1))

print("Column wise sum:", np.sum(arr, axis=0))

sorted_arr = np.sort(arr.flatten())
print("2nd Maximum:", sorted_arr[-2])