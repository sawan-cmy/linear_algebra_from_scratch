from typing import List
import math

# vector is a type alias that represents a list of floating-point numbers
# This makes the code more readable when working with vector operations
vector = List[float]

# Example vector: stores physical measurements (height, weight, age)
# This is a 3-dimensional vector representing a person's characteristics
height_weight_age = [70, #inches
                     170,#pounds
                     40] # years

# Example vector: stores exam scores across 4 different tests
# This is a 4-dimensional vector representing student performance
grade = [95, # exam 1
         80, # exam 2
         75, # exam 3
         62  # exam 4
        ]

def add(v: vector, w: vector) -> vector:
    """
    add() does: takes two vectors and returns their sum by adding each element
    
    Math Formula: v + w = [v₁ + w₁, v₂ + w₂, v₃ + w₃, ..., vₙ + wₙ]
    Where n is the number of elements in the vectors
    
    Example: add([1, 2, 3], [4, 5, 6]) returns [5, 7, 9]
    Used for combining vectors like adding two sets of measurements together
    """
    # Ensures both vectors have the same length (required for vector addition)
    assert len(v) == len(w), "vectors must be the same length"
    # zip() pairs up elements from v and w, then adds each pair together
    return [v_i + w_i for v_i, w_i in zip(v, w)]

assert add([1, 2, 3], [4, 5, 6]) == [5, 7, 9]

def subtract(v: vector, w: vector) -> vector:
    """
    subtract() does: takes two vectors and returns their difference by subtracting 
    elements of w from elements of v
    
    Math Formula: v - w = [v₁ - w₁, v₂ - w₂, v₃ - w₃, ..., vₙ - wₙ]
    Where n is the number of elements in the vectors
    
    Example: subtract([5, 7, 9], [4, 5, 6]) returns [1, 2, 3]
    Used for finding the change or difference between two vectors
    """
    # Ensures both vectors have the same length (required for vector subtraction)
    assert len(v) == len(w), "vectors must be the same length"
    # zip() pairs up elements from v and w, then subtracts w from v element-wise
    return [v_i - w_i for v_i, w_i in zip(v, w)]

assert subtract([5, 7, 9], [4, 5, 6]) == [1, 2, 3]


def vactor_sum(vectors: list[vector]) -> vector:
    """
    vactor_sum() does: takes a list of multiple vectors and adds them all together
    Returns a single vector where each element is the sum of all corresponding elements
    
    Math Formula: result[i] = sum of vectors[j][i] for all j
    result = [∑v₁⁽ʲ⁾, ∑v₂⁽ʲ⁾, ∑v₃⁽ʲ⁾, ..., ∑vₙ⁽ʲ⁾] where (j) is the vector index
    
    Example: vactor_sum([[1, 2], [3, 4], [5, 6]]) returns [9, 12]
    Calculation: [1+3+5, 2+4+6] = [9, 12]
    Used for aggregating multiple vectors like summing sales across multiple stores
    """
    # Ensures at least one vector is provided (can't sum empty list)
    assert vectors, "no vectors provided!"
    # Get the length of the first vector to check all others match this size
    num_elements = len(vectors[0])
    # Ensures all vectors have the same number of elements
    assert all(len(v) == num_elements for v in vectors), "different sizes!"
    # For each position i, sum all the elements at that position across all vectors
    # Then collect these sums into a single result vector
    return [sum(vector[i] for vector in vectors)
            for i in range(num_elements)]
assert vactor_sum([[1, 2], [3, 4], [5, 6]]) == [9, 12]

def scalar_multiply(c: float, v: vector) -> vector:
    """
    scalar_multiply() does: takes a number (scalar) and a vector, and returns a new vector
    where each element of the original vector is multiplied by the scalar
    
    Math Formula: c * v = [c * v₁, c * v₂, c * v₃, ..., c * vₙ]
    Where n is the number of elements in the vector
    
    Example: scalar_multiply(2, [1, 2, 3]) returns [2, 4, 6]
    Used for scaling vectors like adjusting measurements by a factor
    """
    # Multiplies each element of the vector by the scalar c
    return [c * v_i for v_i in v]
assert scalar_multiply(2, [1, 2, 3]) == [2, 4, 6]


def vector_mean(vectors: List[vector]) -> vector:
    """
    vector_mean() does: takes a list of vectors and returns a new vector where each element
    is the mean (average) of the corresponding elements from the input vectors
    
    Math Formula: mean[i] = (v₁[i] + v₂[i] + ... + vₘ[i]) / m
    Where m is the number of vectors and i is the index of the element
    
    Example: vector_mean([[1, 2], [3, 4], [5, 6]]) returns [3, 4]
    Calculation: [(1+3+5)/3, (2+4+6)/3] = [3, 4]
    Used for finding the average vector like calculating average scores across students
    """
    # Get the number of vectors to calculate the mean
    num_vectors = len(vectors)
    # Use vactor_sum to get the total sum of all vectors, then divide by num_vectors
    return scalar_multiply(1/num_vectors, vactor_sum(vectors))

assert vector_mean([[1, 2], [3, 4], [5, 6]]) == [3, 4]

def dot(v: vector, w: vector) -> float:
    """
    dot() does: takes two vectors and returns their dot product, which is a single number
    calculated by multiplying corresponding elements and summing those products
    
    Math Formula: v · w = v₁ * w₁ + v₂ * w₂ + v₃ * w₃ + ... + vₙ * wₙ
    Where n is the number of elements in the vectors
    
    Example: dot([1, 2, 3], [4, 5, 6]) returns 32
    Calculation: (1*4) + (2*5) + (3*6) = 4 + 10 + 18 = 32
    Used for measuring similarity between vectors or projecting one vector onto another
    """
    # Ensures both vectors have the same length (required for dot product)
    assert len(v) == len(w), "vectors must be the same length"
    # Multiply corresponding elements and sum the results to get the dot product
    return sum(v_i * w_i for v_i, w_i in zip(v, w))

assert dot([1, 2, 3], [4, 5, 6]) == 32 # (1*4) + (2*5) + (3*6) = 4 + 10 + 18 = 32

def sum_of_squares(v: vector) -> float:
    """
    sum_of_squares() does: takes a vector and returns the sum of the squares of its elements
    
    Math Formula: sum_of_squares(v) = v₁² + v₂² + v₃² + ... + vₙ²
    Where n is the number of elements in the vector
    
    Example: sum_of_squares([1, 2, 3]) returns 14
    Calculation: (1²) + (2²) + (3²) = 1 + 4 + 9 = 14
    Used for calculating the magnitude of a vector or in distance calculations
    """
    # Squares each element of the vector and sums them up to get the total
    return dot(v, v) # This is equivalent to sum(v_i * v_i for v_i in v)

def magnitude(v: vector) -> float:
    """
    magnitude() does: takes a vector and returns its magnitude (length) by taking the square root
    of the sum of squares of its elements
    
    Math Formula: ||v|| = sqrt(v₁² + v₂² + v₃² + ... + vₙ²)
    Where n is the number of elements in the vector
    
    Example: magnitude([3, 4]) returns 5
    Calculation: sqrt((3²) + (4²)) = sqrt(9 + 16) = sqrt(25) = 5
    Used for measuring the length of a vector or distance from the origin
    """
    # The magnitude is the square root of the sum of squares of the vector's elements
    return math.sqrt(sum_of_squares(v))

assert magnitude([3, 4]) == 5

def squared_distance(v: vector, w: vector) -> float:
    """
    squared_distance() does: takes two vectors and returns the squared distance between them
    calculated as the sum of the squares of the differences of their corresponding elements
    
    Math Formula: squared_distance(v, w) = (v₁ - w₁)² + (v₂ - w₂)² + ... + (vₙ - wₙ)²
    Where n is the number of elements in the vectors
    
    Example: squared_distance([1, 2], [4, 6]) returns 25
    Calculation: ((1-4)²) + ((2-6)²) = (-3)² + (-4)² = 9 + 16 = 25
    Used for measuring how far apart two vectors are without taking the square root
    """
    # Ensures both vectors have the same length (required for distance calculation)
    assert len(v) == len(w), "vectors must be the same length"
    # Calculate the difference between v and w, then return the sum of squares of that difference
    return sum_of_squares(subtract(v, w))
assert squared_distance([1, 2], [4, 6]) == 25

def distance(v: vector, w: vector) -> float:
    """
    distance() does: takes two vectors and returns the distance between them by taking the square root
    of the squared distance
    
    Math Formula: distance(v, w) = sqrt((v₁ - w₁)² + (v₂ - w₂)² + ... + (vₙ - wₙ)²)
    Where n is the number of elements in the vectors
    
    Example: distance([1, 2], [4, 6]) returns 5
    Calculation: sqrt(((1-4)²) + ((2-6)²)) = sqrt(25) = 5
    Used for measuring how far apart two vectors are in terms of actual distance
    """
    # The distance is the square root of the squared distance between v and w
    return math.sqrt(squared_distance(v, w))

assert distance([1, 2], [4, 6]) == 5

def distance_from_origin(v: vector) -> float:
    """
    distance_from_origin() does: takes a vector and returns its distance from the origin (0, 0, ..., 0)
    by calculating the magnitude of the vector
    
    Math Formula: distance_from_origin(v) = ||v|| = sqrt(v₁² + v₂² + v₃² + ... + vₙ²)
    Where n is the number of elements in the vector
    
    Example: distance_from_origin([3, 4]) returns 5
    Calculation: sqrt((3²) + (4²)) = sqrt(9 + 16) = sqrt(25) = 5
    Used for measuring how far a point is from the origin point (0, 0)
    """
    # Returns the magnitude of the vector, which is the distance from the origin
    return magnitude(v)

# Another type alias for a matrix, which is a list of vectors (list of lists of floats)
matrix = List[list[float]]
from typing import Tuple

A = [[1, 2, 3], # A is a 2x3 matrix
     [4, 5, 6]]

B = [[1, 2],    # B is a 3x2 matrix
     [3, 4],
     [5, 6]]

def shape(A: matrix) -> tuple[int, int]:
    """
    shape() does: takes a matrix and returns a tuple representing the number of rows and columns
    
    Math Formula: shape(A) = (number of rows, number of columns)
    
    Example: shape([[1, 2, 3], [4, 5, 6]]) returns (2, 3)
    Calculation: A has 2 rows and 3 columns
    Used for understanding the dimensions of a matrix before performing operations on it
    """
    # The number of rows is the length of the matrix (number of sublists)
    num_rows = len(A)
    # The number of columns is the length of the first row (assuming all rows have the same length)
    num_cols = len(A[0]) if A else 0
    return num_rows, num_cols

assert shape([[1, 2, 3], [4, 5, 6]]) == (2, 3) # A has 2 rows and 3 columns

def get_row(A: matrix, i: int) -> vector:
    """
    get_row() does: takes a matrix and an index i, and returns the i-th row of the matrix as a vector
    
    Math Formula: get_row(A, i) = A[i]
    
    Example: get_row([[1, 2, 3], [4, 5, 6]], 0) returns [1, 2, 3]
    Calculation: The 0-th row of A is [1, 2, 3]
    Used for accessing specific rows of a matrix for operations like row reduction
    """
    return A[i]
def get_column(A: matrix, j: int) -> vector:
    """
    get_column() does: takes a matrix and an index j, and returns the j-th column of the matrix as a vector
    
    Math Formula: get_column(A, j) = [A[0][j], A[1][j], ..., A[m-1][j]]
    Where m is the number of rows in the matrix
    
    Example: get_column([[1, 2, 3], [4, 5, 6]], 1) returns [2, 5]
    Calculation: The 1st column of A is [2, 5]
    Used for accessing specific columns of a matrix for operations like column reduction
    """
    return [A_i[j] for A_i in A]

from typing import Callable

def make_matrix(num_rows: int,
                num_cols: int,
                entry_fn: Callable[[int, int], float]) -> matrix:
    """
    make_matrix() does: creates a matrix with num_rows rows and num_cols columns, where each
    element at position (i, j) is calculated using the entry_fn function
    
    Math Formula: M = [entry_fn(i, j)] where i ∈ [0, num_rows) and j ∈ [0, num_cols)
    
    Example: make_matrix(2, 3, lambda i, j: i + j) returns [[0, 1, 2], [1, 2, 3]]
    Calculation: 
        - Position (0,0): entry_fn(0, 0) = 0 + 0 = 0
        - Position (0,1): entry_fn(0, 1) = 0 + 1 = 1
        - Position (1,0): entry_fn(1, 0) = 1 + 0 = 1
    
    Used for dynamically generating matrices based on a mathematical function or rule
    """
    # Outer loop: iterate through each row index i from 0 to num_rows-1
    # For each row, we create a list of num_cols elements
    return [[entry_fn(i, j)             # call the function with row index i and column index j
             for j in range(num_cols)]  # inner loop: create [entry_fn(i, 0), entry_fn(i, 1), ..., entry_fn(i, num_cols-1)]
             for i in range(num_rows)]  # outer loop: repeat this list creation for each row i

def identity_matrix(n: int) -> matrix:
    """
    identity_matrix() does: creates an n x n identity matrix where the diagonal elements are 1
    and all other elements are 0
    
    Math Formula: I_n = [1 if i == j else 0] where i is row index and j is column index
                       = [δᵢⱼ] where δᵢⱼ is the Kronecker delta function
    
    Example: identity_matrix(3) returns:
        [[1, 0, 0],
         [0, 1, 0],
         [0, 0, 1]]
    
    Explanation:
    - Diagonal elements (i == j): 1
    - Off-diagonal elements (i ≠ j): 0
    
    Used for creating identity matrices which act as multiplicative identity in matrix operations
    (A × I = A, meaning multiplying by identity matrix doesn't change the matrix)
    """
    # Uses make_matrix to create an n x n matrix where:
    # - If row index i equals column index j (diagonal): return 1
    # - Otherwise (off-diagonal): return 0
    return make_matrix(n, n, lambda i, j: 1 if i == j else 0)  
assert identity_matrix(3) == [[1, 0, 0], [0, 1, 0], [0, 0, 1]]