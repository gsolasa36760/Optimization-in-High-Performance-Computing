"""Initializing a large matrix with random values allows for testing different traversal methods. Optimizing cache access by iterating through
rows ensures better performance due to improved memory access patterns. Comparing execution times for optimized and non-optimized traversals
highlights the efficiency differences in accessing matrix elements.
"""

import numpy as np
import time

# Initializing a large matrix with random values
matrix_size = 1000
matrix = np.random.rand(matrix_size, matrix_size)

# Performing an optimized cache access with row-major order traversal
def cache_optimized_traversal(matrix):
    total = 0
    for row in matrix:
        for value in row:
            total += value
    return total

# Performing a non-optimized cache access with column-major order traversal
def non_optimized_traversal(matrix):
    total = 0
    for col in range(matrix.shape[1]):
        for row in range(matrix.shape[0]):
            total += matrix[row, col]
    return total

# Measuring the execution time for optimized traversal
start_time = time.time()
cache_optimized_traversal(matrix)
optimized_time = time.time() - start_time

# Measuring the execution time for non-optimized traversal
start_time = time.time()
non_optimized_traversal(matrix)
non_optimized_time = time.time() - start_time

# Printing the execution times for both approaches
print(f"Optimized traversal time: {optimized_time:.6f} seconds")
print(f"Non-optimized traversal time: {non_optimized_time:.6f} seconds")
