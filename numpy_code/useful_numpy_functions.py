"""
- np.where(), np.unique()
- np.isnan(), np.isinf(), np.isnan().any()
- np.clip()
- Sorting: np.sort(), argsort()

"""
import numpy as np

#####################----- np.where() -----####################
"""
np.where is a NumPy function used for conditional element selection or indexing. 
It works in two main ways, depending on how you use it.

Syntax (3 arguments) – Conditional Replacement
    np.where(condition, value_if_true, value_if_false)
    Returns an array where each element is chosen based on the condition.
"""


# a = np.array([10, 20, 30, 40])
# result = np.where(a > 25, 1, 0)
# print(result)


# a = np.array([[10, 20, 30, 40]])
# result = np.where(a > 25, 1, 0)[0]
# print(result)

"""
Syntax (1 argument) – Indices of True Condition
    np.where(condition)
    Returns the indices where the condition is True.
"""

# a = np.array([5, 15, 25, 35])
# indices = np.where(a > 20)[0]
# print(indices)

"""
🧠 Summary:
Usage	What It Does
np.where(condition)	Returns indices where condition is True
np.where(cond, x, y)	Returns array choosing x if cond else y
"""

#####################----- np.unique() -----####################
"""
np.unique is a NumPy function used to find unique values in an array. It's commonly used for tasks like removing duplicates, counting unique elements, or preparing categorical data.

Syntax
    np.unique(array, return_index=False, return_inverse=False, return_counts=False)
"""
#########--- 1D
# #1. Basic Example – Get Unique Elements
#
# a = np.array([1, 2, 2, 3, 4, 4, 4])
# unique_values = np.unique(a)
# print(unique_values)
# #Output: [1 2 3 4]
#
# #2. With return_counts=True – Frequency of Each Unique Value
#
# unique_values, counts = np.unique(a, return_counts=True)
# print(unique_values)
# print(counts)
# # Output:
# # [1 2 3 4]
# # [1 2 1 3]
# #1 appears once, 2 appears twice, etc.
#
# #3. With return_index=True – First Occurrence Index
# unique_values, indices = np.unique(a, return_index=True)
# print(unique_values)
# print(indices)
# # Output:
# # [1 2 3 4]
# # [0 1 3 4]
# #indices shows where each unique value first appeared.
#
# #4. With return_inverse=True – Reconstruct Original Array
#
# unique_values, inverse = np.unique(a, return_inverse=True)
# print(unique_values)
# print(inverse)
# # Output:
# # [1 2 3 4]
# # [0 1 1 2 3 3 3]
#
# #You can reconstruct a as:
# reconstructed = unique_values[inverse]
# print(reconstructed)
#
#
# #####---2D
#
# a = np.array([[1, 2, 2],
#               [3, 1, 4]])
#
# # 1.return_index=True
# # Gives indices of the first occurrences (in the flattened version)
# vals, indices = np.unique(a, return_index=True)
#
# print("Unique values:", vals)
# print("First indices:", indices)
# # Output:
# # Unique values: [1 2 3 4]
# # First indices: [0 1 3 5]
# #Example: 1 first appears at index 0, 2 at 1, 3 at 3, 4 at 5.
#
#
# #2.return_inverse=True
# #Gives an array that can reconstruct the original array from the unique values.
#
# vals, inv = np.unique(a, return_inverse=True)
# print("Unique values:", vals)
# print("Inverse array:", inv)
# # Output:
# # Unique values: [1 2 3 4]
# # Inverse array: [0 1 1 2 0 3]
#
# # Now, if you do:
# reconstructed = vals[inv]
# print(reconstructed)
# # Output:
# # [1 2 2 3 1 4]
# # That’s the flattened original array.
#
# #return_counts=True
# # Gives the number of times each unique value appears.
#
# vals, counts = np.unique(a, return_counts=True)
# print("Unique values:", vals)
# print("Counts:", counts)
# Output:
# Unique values: [1 2 3 4]
# Counts: [2 2 1 1]
# 1 and 2 appear twice, 3 and 4 appear once.
"""
Summary Table
          Parameter	        Description
        return_index	 Indices of first occurrences
        return_counts	 Count of each unique element
        return_inverse	 Indices to reconstruct the original array
"""


#####################----- np.isnan() -----####################


# a = np.array([1, np.nan, 2, np.nan, 3])
# print(np.isnan(a))
# a = np.array([1, np.nan, 2, np.nan, 3])
# print(np.sum(np.isnan(a)))
# a = np.array([1, np.nan, 2, np.nan, 3])
# a[np.isnan(a)]=0
# print(a)
# a = np.array([1,None, 2, np.nan, 3])
# print(np.isnan(a)) #for None np.isnan() will not work


#####################----- np.isinf() -----####################
"""
Syntax:np.isinf(array)
What It Does
    Returns a boolean array where each element is:
    True if it's +inf or -inf
    False otherwise
"""
# Example 1 – Detect Positive and Negative Infinity

# a = np.array([1, np.inf, -np.inf, 5, np.nan])
# print(np.isinf(a))
# Output:
# [False  True  True False False]

#Example 2 – Count Infinite Values
# print(np.sum(np.isinf(a)))

#####################----- any()/all() -----####################

# a = np.array([1, np.inf, -np.inf, 5, np.nan])
# print(np.isinf(a).any())
# print(np.isinf(a).all())
# print(np.isnan(a).any())
#####--- in list
# l=[True,False,True]
# print(any(l))
# # print(all(l))
# l=[[True,False],[False,False],[True,True]]
# print(any(l))
# print(all(l))  #it is based on objects if list is not empty then True else False
# l=[[True,False],[False,False],[True,True],[]]
# print(all(l))
####---in array
# A = np.array([
#     [0, 0, 0],
#     [1, 1, 0],
#     [1, 1, 1]
# ])
#
# # 1. A.any() → Whole array
# print(A.any())
#         # Checks if any element is non-zero
#         # Result: True
#
# # 2. A.all() → Whole array
# print(A.all())
#     #Checks if all elements are non-zero
#     #Result: False (due to 0s)
#
# #####----Axis-wise Operations
# # 3. A.any(axis=0) → Column-wise
# print(A.any(axis=0))
#     # Column check:
#     #     Col 0: [0, 1, 1] → ✅ True
#     #     Col 1: [0, 1, 1] → ✅ True
#     #     Col 2: [0, 0, 1] → ✅ True
#
#     # Output:
#         # array([True, True, True])
# #4. A.any(axis=1) → Row-wise
# print(A.any(axis=1))
#     # Row check:
#     #     Row 0: [0, 0, 0] → ❌ False
#     #     Row 1: [1, 1, 0] → ✅ True
#     #     Row 2: [1, 1, 1] → ✅ True
#
#     # Output:
#     #     array([False, True, True])
# # 5. A.all(axis=0) → Column-wise
# print(A.all(axis=0))
#     # Column check:
#     #     Col 0: [0, 1, 1] → ❌ False
#     #     Col 1: [0, 1, 1] → ❌ False
#     #     Col 2: [0, 0, 1] → ❌ False
#
#     # Output:
#         # array([False, False, False])
# # 6. A.all(axis=1) → Row-wise
# print(A.all(axis=1))
#     # Row check:
#     #     Row 0: [0, 0, 0] → ❌ False
#     #     Row 1: [1, 1, 0] → ❌ False
#     #     Row 2: [1, 1, 1] → ✅ True
#
#     # Output:
#         # array([False, False, True])
"""        
##Final Summary (using A.any() and A.all() style)
        Function	        Meaning	                Result
            A.any()         Any non-zero?	            True
            A.all()     	All non-zero?	            False
            A.any(axis=0)	Any in each column	        [True, True, True]
            A.any(axis=1)	Any in each row	            [False, True, True]
            A.all(axis=0)	All in each column	        [False, False, False]
            A.all(axis=1)	All in each row	            [False, False, True]


"""

#####################----- np.clip() -----####################

"""
np.clip() is a useful NumPy function to limit (or "clip") the values in an array within a specified minimum and/or maximum range.

Syntax
    np.clip(array, a_min, a_max)
        array: input array
        a_min: lower bound
        a_max: upper bound
    Any value less than a_min is set to a_min, and any value greater than a_max is set to a_max.
"""
#Example 1 – Basic Usage

# a = np.array([1, 5, 10, 15, 20])
# clipped = np.clip(a, 5, 15)
# print(clipped)
# # Output:
# # [ 5  5 10 15 15]
# #Values < 5 are replaced with 5, and values > 15 replaced with 15.
#
#
# #Example 2 – Only Max Limit
# np.clip(a, None, 12)
# # Output:
# # [ 1  5 10 12 12]
# # values above 12 are clipped to 12. None means no lower bound.
#
#
# #Example 3 – Only Min Limit
# np.clip(a, 8, None)
# # Output:
# # [ 8  8 10 15 20]
# # Values below 8 are raised to 8.
#
# # Example 4 – On 2D Arrays
# b = np.array([[2, 4, 6],
#               [8, 10, 12]])
# clipped = np.clip(b, 5, 10)
# print(clipped)
# # Output:
# # [[ 5  5  6]
# #  [ 8 10 10]]
"""
Use Cases
    Use Case	                            Why Use np.clip()
    Normalize within a fixed range	    Prevents outliers from dominating data
    Bound sensor/ML data	            Keeps values within a safe range
    Image processing	                Cap pixel values between 0–255
"""


#####################----- np.sort() -----####################



"""
np.sort() is a NumPy function used to sort arrays in ascending order by default.
It works on 1D, 2D, or nD arrays, and can sort along a specific axis.

Syntax:np.sort(array, axis=-1, kind='quicksort', order=None)
    Parameters:
        array: Input array
        axis: Axis along which to sort (default: -1 = last axis)
        kind: Sorting algorithm: 'quicksort', 'mergesort', 'heapsort', 'stable'
        order: For structured arrays (optional)
"""
#Example 1 – Sort a 1D array
# a = np.array([3, 1, 4, 2])
# print(np.sort(a))
# # Output:
# # [1 2 3 4]
# #Original array is not modified (np.sort returns a copy).
#
#
# #Example 2 – Sort a 2D array (default: row-wise)
# b = np.array([[3, 2], [4, 1]])
# print(np.sort(b))
# # Output:
# # [[1 3]
# #  [2 4]]
# # Each row is sorted independently.
#
#
# #Example 3 – Column-wise sort
# print(np.sort(b, axis=0))
# # Output:
# # [[3 1]
# #  [4 2]]
# # Sorts each column independently (top to bottom).
#
#
# #Example 4 – Descending Order
# # NumPy doesn’t have a direct descending=True option. Use slicing:
# a = np.array([3, 1, 4, 2])
# sorted_desc = np.sort(a)[::-1]
# print(sorted_desc)
# # Output:
# # [4 3 2 1]
#
# # Example 5 – kind Parameter
# np.sort(a, kind='heapsort')
# np.sort(a, kind='mergesort')
# np.sort(a, kind='stable')  # Keeps equal elements in original order
#
#
# #Example 6 – Sort structured arrays using order
# dt = np.dtype([('name', 'U10'), ('age', int)])
# people = np.array([('Alice', 25), ('Bob', 20), ('Charlie', 23)], dtype=dt)
# sorted_people = np.sort(people, order='age')
# print(sorted_people)
# # Output:
# # [('Bob', 20) ('Charlie', 23) ('Alice', 25)]
"""
Summary
    Feature	                        Example
    Sort 1D array               	np.sort(a)
    Sort rows (axis=-1)         	np.sort(arr)
    Sort columns (axis=0)	        np.sort(arr, axis=0)
    Descending order	            np.sort(a)[::-1]
    Stable sort	                    np.sort(a, kind='stable')
    Structured sort by field    	np.sort(arr, order='field_name')
"""


#####################----- np.argsort() -----####################
"""
Syntax:
        np.argsort(array, axis=-1, kind='quicksort')
        Returns the indices that would sort the array.
Works similarly to np.sort() but returns positions, not values.

"""
# a = np.array([10, 5, 30, 20])
# indices = np.argsort(a)
# print(indices)
# print(a[indices])

# a = np.array([10, 5, 30, 20])
# descending_indices = np.argsort(a)[::-1]
# print(a[descending_indices])

# b = np.array([[8, 4, 2],
#               [1, 9, 6]])
# indices = np.argsort(b)
# print(indices)
# indices = np.argsort(b,axis=1)
# print(indices)
# indices = np.argsort(b,axis=0)
# print(indices)

