import numpy as np

grades = np.array([85, 90, 78, 95])
print(grades)

matrix = np.array([[1, 2], [3, 4]])
print(matrix)

print(grades.size)
print(grades.dtype)


print(matrix.shape)     # (2, 2) : rows and columns
print(matrix.ndim)      # 2: number pf dimensions
print(matrix.size)      # 4: total elements
print(matrix.dtype)     # Data type of the elements

print(np. mean (grades))      # Average
print(np. median (grades))    # Middle Value
print(np. max (grades))       # Highest Grade
print(np. min (grades))       # Lowest Grade
print(np. sum (grades))       # Total
print(np. std (grades))       #Population standard deviation


print (grades[grades >= 90])
print (np.sum(grades >=80))
result = np.where (grades >= 80, "Pass", "Fail")

