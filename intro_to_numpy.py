import intro_to_numpy as np

# 1D_Array
print(f"1d array")
array_1d = np.array([1, 2, 3, 4, 5])
print(array_1d)
print(array_1d[0])

# 2D_Array
print(f"2d array")
array_2d = np.array([[1, 2, 3], [4, 5, 6]])
print(array_2d)

# 3D_Array
print(f"3d array")
array_3d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]])
print(array_3d)

print(f"mean")
print(array_1d.mean())  # mittelwert
print(f"standard deviation")
print(array_1d.std())
print(f"2 times of 2nd array")
print(array_2d * 2)
print(f"reshaping 1st array to 5 rows and 1 column")
reshaped = array_1d.reshape(5, 1)
print(reshaped)
print(array_2d[0, 1])
