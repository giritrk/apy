
import numpy as np

# Creating arrays
a = np.array([10, 20, 30, 40, 50])
b = np.array([1, 2, 3, 4, 5])

print("Array A:", a)
print("Array B:", b)

# Arithmetic operations
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)

# Array operations
print("Square of Array A:", a ** 2)
print("Square Root of Array A:", np.sqrt(a))

# Finding maximum and minimum
print("Maximum value:", np.max(a))
print("Minimum value:", np.min(a))

# Finding sum and mean
print("Sum of Array A:", np.sum(a))
print("Mean of Array A:", np.mean(a))

# Sorting an array
c = np.array([40, 10, 50, 20, 30])
print("Original Array:", c)
print("Sorted Array:", np.sort(c))

# Reshaping an array
d = np.array([1, 2, 3, 4, 5, 6])
print("Reshaped Array:")
print(d.reshape(2, 3))

