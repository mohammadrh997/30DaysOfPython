import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

# =============================================================
# Day 24: Statistics & NumPy - Summary & Reference
# =============================================================


# -------------------------------------------------------------
# 1. Creating NumPy Arrays
# -------------------------------------------------------------

# From a list
python_list = [1, 2, 3, 4, 5]
numpy_array = np.array(python_list)
print(numpy_array)        # [1 2 3 4 5]
print(type(numpy_array))  # <class 'numpy.ndarray'>

# From a 2D list
two_dimensional_list = [[0, 1, 2], [3, 4, 5], [6, 7, 8]]
numpy_2d = np.array(two_dimensional_list)
print(numpy_2d)

# Zeros and Ones
numpy_zeros = np.zeros((3, 3), dtype=int)   # 3x3 matrix of zeros
numpy_ones = np.ones((3, 3), dtype=int)     # 3x3 matrix of ones
print(numpy_zeros)
print(numpy_ones)


# -------------------------------------------------------------
# 2. Array Properties
# -------------------------------------------------------------

numpy_array = np.array([1, 2, 3, 4, 5])

print(numpy_array.dtype)   # int64 — data type of items
print(numpy_array.shape)   # (5,) — shape as tuple (rows, cols)
print(numpy_array.size)    # 5 — total number of items
print(numpy_array.ndim)    # 1 — number of dimensions


# -------------------------------------------------------------
# 3. Data Types & Conversion
# -------------------------------------------------------------

int_array = np.array([-3, -2, -1, 0, 1, 2, 3])
float_array = np.array([-3, -2, -1, 0, 1, 2, 3], dtype=float)
print(int_array.dtype)    # int64
print(float_array.dtype)  # float64

# Convert types using astype()
float_to_int = float_array.astype('int')
int_to_str = int_array.astype('int').astype('str')
print(float_to_int)  # [-3 -2 -1  0  1  2  3]
print(int_to_str)    # ['-3' '-2' '-1' '0' '1' '2' '3']


# -------------------------------------------------------------
# 4. Mathematical Operations (element-wise, no loop needed)
# -------------------------------------------------------------

numpy_array = np.array([1, 2, 3, 4, 5])

print(numpy_array + 10)   # [11 12 13 14 15]
print(numpy_array - 2)    # [-1  0  1  2  3]
print(numpy_array * 2)    # [ 2  4  6  8 10]
print(numpy_array / 2)    # [0.5 1.  1.5 2.  2.5]
print(numpy_array % 2)    # [1 0 1 0 1]
print(numpy_array // 2)   # [0 1 1 2 2]
print(numpy_array ** 2)   # [ 1  4  9 16 25]

# NOTE: operations return a NEW array, original is unchanged
print(numpy_array)  # [1 2 3 4 5] — unchanged


# -------------------------------------------------------------
# 5. Slicing NumPy Arrays
# -------------------------------------------------------------

numpy_array = np.array([1, 2, 3, 4, 5])

print(numpy_array[0])     # 1 — first item
print(numpy_array[-1])    # 5 — last item
print(numpy_array[1:3])   # [2 3] — index 1 to 2
print(numpy_array[::2])   # [1 3 5] — every other item
print(numpy_array[::-1])  # [5 4 3 2 1] — reversed

# 2D slicing
numpy_2d = np.array([[0, 1, 2], [3, 4, 5], [6, 7, 8]])
print(numpy_2d[0])        # [0 1 2] — first row
print(numpy_2d[0][1])     # 1 — row 0, column 1
print(numpy_2d[:, 0])     # [0 3 6] — entire first column
print(numpy_2d[::, ::-1]) # reverse columns


# -------------------------------------------------------------
# 6. Boolean Indexing (filtering without a loop)
# -------------------------------------------------------------

numpy_array = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

print(numpy_array[numpy_array > 5])          # [6 7 8 9 10]
print(numpy_array[numpy_array % 2 == 0])     # [2 4 6 8 10] — evens
print(numpy_array > 5)                        # [F F F F F T T T T T] — bool array


# -------------------------------------------------------------
# 7. Statistical Functions
# -------------------------------------------------------------

numpy_array = np.array([1, 2, 3, 4, 5])

print(np.min(numpy_array))     # 1
print(np.max(numpy_array))     # 5
print(np.mean(numpy_array))    # 3.0
print(np.median(numpy_array))  # 3.0
print(np.std(numpy_array))     # standard deviation
print(np.var(numpy_array))     # variance
print(np.sum(numpy_array))     # 15

# axis parameter for 2D arrays
two_dimension_array = np.array([[1, 2, 3], [4, 55, 44], [7, 8, 9]])
print(np.amin(two_dimension_array, axis=0))  # min per column: [1 2 3]
print(np.amax(two_dimension_array, axis=0))  # max per column: [7 55 44]
print(np.amin(two_dimension_array, axis=1))  # min per row: [1 4 7]
print(np.amax(two_dimension_array, axis=1))  # max per row: [3 55 9]


# -------------------------------------------------------------
# 8. Random Numbers
# -------------------------------------------------------------

# Uniform random integers between low and high
print(np.random.randint(0, 10, 5))   # 5 random ints between 0-9

# Normal distribution (bell curve)
# np.random.normal(mean, std_deviation, number_of_samples)
normal_array = np.random.normal(79, 15, 80)
print(normal_array)

# Clip values to valid range (e.g. exam scores 0-100)
scores = np.clip(normal_array.astype(int), 0, 100)
print(scores)


# -------------------------------------------------------------
# 9. arange and linspace
# -------------------------------------------------------------

# arange: evenly spaced values with a step
print(np.arange(0, 10, 2))        # [0 2 4 6 8] — step of 2
print(np.arange(0, 1, 0.1))       # [0.  0.1 0.2 ... 0.9]

# linspace: evenly spaced values between two numbers
print(np.linspace(0, 10, 5))      # [0.  2.5  5.  7.5  10.]
print(np.linspace(0, 1, 11))      # [0.  0.1  0.2 ... 1.0]


# -------------------------------------------------------------
# 10. Matrix Operations
# -------------------------------------------------------------

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print(A * B)      # element-wise multiplication
print(A @ B)      # matrix multiplication
print(A.T)        # transpose


# -------------------------------------------------------------
# 11. Repeating Sequences
# -------------------------------------------------------------

# tile: repeat whole array
print(np.tile([1, 2, 3], 3))      # [1 2 3 1 2 3 1 2 3]

# repeat: repeat each element
print(np.repeat([1, 2, 3], 3))    # [1 1 1 2 2 2 3 3 3]


# -------------------------------------------------------------
# 12. Plotting with matplotlib (run in Jupyter for inline display)
# -------------------------------------------------------------

normal_array = np.random.normal(79, 15, 80)
plt.hist(normal_array, color='grey', bins=50)
plt.title('Normal Distribution')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.show()


# -------------------------------------------------------------
# 13. Statistics with scipy
# -------------------------------------------------------------

np_normal_dis = np.random.normal(5, 0.5, 1000)
print('min:    ', np.min(np_normal_dis))
print('max:    ', np.max(np_normal_dis))
print('mean:   ', np.mean(np_normal_dis))
print('median: ', np.median(np_normal_dis))
print('mode:   ', stats.mode(np_normal_dis))
print('std:    ', np.std(np_normal_dis))