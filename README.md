# Linear Algebra from Scratch

A Python project implementing fundamental linear algebra concepts without external libraries (except for type hints and math module).

## Description

This project provides implementations of core linear algebra operations including:

- **Vector Operations**
  - Vector addition and subtraction
  - Scalar multiplication
  - Dot product
  - Vector magnitude and normalization
  
- **Additional Operations**
  - Distance calculations
  - And more advanced operations

The goal is to understand the mathematical foundations of linear algebra by implementing algorithms from first principles.

## Project Structure

```
linear_algebra_from_scratch/
├── linear_algebra_from_scratch1.py   # Main implementation
├── .gitignore                        # Git ignore file
└── README.md                         # This file
```

## Usage

To use the vector operations in your code:

```python
from linear_algebra_from_scratch1 import add, subtract, dot_product

# Add two vectors
result = add([1, 2, 3], [4, 5, 6])
print(result)  # [5, 7, 9]

# Calculate dot product
dot = dot_product([1, 2, 3], [4, 5, 6])
print(dot)  # 32
```

## Features

- Pure Python implementation - no numpy or scipy dependencies
- Type hints for better code clarity
- Comprehensive docstrings explaining the mathematics
- Assertions for input validation
- Example usage with real-world scenarios

## Requirements

- Python 3.7+

## Installation

Simply clone or download the repository:

```bash
git clone <repository-url>
cd linear_algebra_from_scratch
```

## Examples

The main file includes example vectors demonstrating practical use cases:

- `height_weight_age`: A 3-dimensional vector representing physical measurements
- `grade`: A 4-dimensional vector representing exam scores

## Mathematical Background

Each function includes:
- Mathematical formula notation
- Practical examples
- Use case explanations
- Input validation

## License

This project is provided as-is for educational purposes.

## Contributing

Feel free to enhance the implementation with additional linear algebra operations!
