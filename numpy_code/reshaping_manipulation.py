import numpy as np
########################--- reshape()&resize() ---##########################
"""
reshape() – Returns a New View (if possible)
Syntax:
    numpy.reshape(a, newshape)
    a.reshape(newshape)
Key Points:
    Returns a new array with a different shape.
    Original array remains unchanged.
    The new shape must be compatible with the number of elements.
"""

a = np.array([1, 2, 3, 4, 5, 6])
# b = a.reshape((2, 3))
#
# print("Original a:", a)
# print("Reshaped b:\n", b)

# print(a.reshape(-1,1))
# b=np.reshape(a,(3,2))
# print(b)
#
# b=np.reshape(a,(3,4))  #new shape must be compatible with the number of elements
# print(b)

"""
Use of -1 in .reshape() in NumPy
    The -1 in .reshape() tells NumPy to automatically calculate that dimension based on the total number of elements.
"""
# arr = np.array([1, 2, 3, 4, 5, 6])
#
# print(arr.reshape(2, 3) )    # reshape to 2 rows, 3 columns
# print(arr.reshape(-1, 3))    # NumPy figures out rows: 6 / 3 = 2 → shape (2, 3)
# print(arr.reshape(3, -1))   # NumPy figures out cols: 6 / 3 = 2 → shape (3, 2)
# print(arr.reshape(-1))      # flatten → shape (6,)



"""
resize() –can Changes the Array In-Place and can return a new view
Syntax:
    numpy.resize(a, new_shape)
    a.resize(new_shape)  # method of array
Key Points:
    Can be used to resize in-place (a.resize(...)) or return a new array (np.resize(...)).
    If new size > original, values are repeated.
    If new size < original, array is truncated.
    In-place resize (a.resize(...)) works only if array is not referenced elsewhere.
"""
# # Resize Function (returns new array)
# a = np.array([1, 2, 3, 4, 5, 6])
# b = np.resize(a, (2, 3))
#
# print("Resized b:\n", b)
# a = np.array([1, 2, 3, 4])
# b = np.resize(a, (2, 3))
#
# print("Resized b:\n", b)
#
# a = np.array([1, 2, 3, 4, 5, 6, 7, 8])
# b = np.resize(a,(2, 3))

# print("Resized b:\n", b)

# a = np.array([1, 2, 3, 4, 5, 6, 7, 8])
# b = a.resize((2, 3))

# print("Resized b:\n", b)

# a = np.array([1, 2, 3, 4, 5, 6])
# np.resize(a, (2, 3))
# print( a)

#Resize Function (inplace-modification)

# a = np.array([1, 2, 3, 4, 5, 6])
# a.resize((2, 3))
# print( a)

# a = np.array([1, 2, 3, 4])
# a.resize( (2, 3))
# print(a)

# a = np.array([1, 2, 3, 4, 5, 6, 7, 8])
# a.resize((2, 3))
# print("Resized b:\n", a)

"""
Summary Table
    Feature	                              reshape() 	resize()
    Returns new array?                  	✅ Yes	     ✅ (if used as function)
    In-place?	                            ❌ No	     ✅ (if used as method)
    Allows repetition?                  	❌ No	     ✅ Yes
    Modifies original?                  	❌ No    	 ✅ Yes (if method)
    Throws error if incompatible shape?	    ✅ Yes	     ❌ No
"""

########################--- ravel()&flatten() ---##########################
"""
ravel() – Returns a Flattened View (if possible)
Syntax:
    array.ravel(order='C')
    np.ravel(array)
Key Points:
    Returns a 1D view (if possible) of the original array.
    Modifies original if view is returned (not copy).
Order:
    'C' – Row-major (default)
    'F' – Column-major
"""
# a = np.array([[1, 2], [3, 4]])
# b = a.ravel()

# print("Original a:\n", a)
# print("Raveled b:", b)

# b[0] = 99
# print("Modified b:", b)
# print("Effect on a:\n", a)
#Changes in b may reflect in a if it's a view.

# a=np.array([[1,2],[3,4]])
# print(a.ravel(order='F'))

# a=np.array([[1,2],[3,4]])
# print(np.ravel(a,order='F'))


"""
flatten() – Always Returns a Copy
Syntax:
    array.flatten(order='C')
Key Points:
    Returns a 1D copy of the array.
    Never modifies original array.
Order:
    'C' – Row-major (default)
    'F' – Column-major    
    
"""
# a = np.array([[1, 2], [3, 4]])
# b = a.flatten()
#
# print("Original a:\n", a)
# print("Flattened b:", b)
#
# b[0] = 99
# print("Modified b:", b)
# print("Effect on a:\n", a)
#a remains unchanged.

# a = np.array([[1, 2], [3, 4]])
# print(np.flatten(a)) #will not work that means it is not function of list
#still flatten is function of numpy arrays but that is not work using np.flatten()

# l=[[1,2],[3,4]]
# print(l.flatten())

# a = np.array([[1, 2], [3, 4]])
# print(a.flatten(order='C'))
# print(a.flatten(order='F'))
"""
Summary
    Feature	                  ravel()	                 flatten()
        Returns                 View (if possible)	        Always a copy
        Modifies original?	    ✅ Possible	                ❌ Never
        Memory Efficient	    ✅ Yes (view)            	❌ No (copy)
        Order Parameter     	✅ Yes ('C', 'F', etc.)	    ✅ Yes ('C', 'F')
        Use Case	            Speed, memory-saving	    Safety, no side effects
        
Use ravel() when you want efficiency and are okay with possible changes affecting the original.
Use flatten() when you want complete isolation from the original array.        
"""

########################--- transpose()& swapaxes() ---##########################

"""
transpose() – Rearranges Axes
syntax:
    array.transpose(*axes)  # OR np.transpose(array, axes)
Key Points:
    Changes the order of axes.
    For 2D arrays: rows ↔ columns.
    For higher dimensions, use axes tuple to reorder.
"""
# Example 1: 2D Transpose

# a = np.array([[1, 2, 3], [4, 5, 6]])
# b = a.transpose()
#
# print("Original a:\n", a)
# print("Transposed b:\n", b)


# Example 2: 3D Transpose

# a = np.random.randint(1, 10, (2, 3, 4))
# b = a.transpose(1, 0, 2)  # swaps axis 0 and 1
# print("Original shape:", a.shape)
# print("Transposed shape:", b.shape)

# Original shape: (2, 3, 4)
# Transposed shape: (3, 2, 4)

# a = np.random.randint(1, 10, (2, 3, 4))
# b = np.transpose(a,(1, 0, 2))  # swaps axis 0 and 1
# print("Original shape:", a.shape)
# print("Transposed shape:", b.shape)

"""
swapaxes() – Swaps Two Specific Axes
syntax:
    array.swapaxes(axis1, axis2)
Key Points:
    Only swaps two axes, nothing more.
    Useful when working with multi-dimensional arrays.
"""
# a = np.random.randint(1, 10, (2, 3, 4))
# b = a.swapaxes(0, 2)
#
# print("Original shape:", a.shape)
# print("Swapped shape:", b.shape)

# a = np.random.randint(1, 10, (2, 3, 4))
# b = np.swapaxes(a,0, 2)
#
# print("Original shape:", a.shape)
# print("Swapped shape:", b.shape)

"""
summary:
    Feature 	         transpose()	                              swapaxes()
    Axes                    Reordering	Can reorder all axes	        Swaps only two axes
    2D Use	                Transposes rows ↔ columns	                Same effect as transpose(1, 0)
    High-Dimensional	    Needs axes tuple/list	                    Takes just two axis values
    Common Use	            Full reordering	Quick                       two-axis swap
    Memory              	Returns a view (no copy) if possible	    ✅ Same

When to Use What?
    Use transpose() when you want full control over all axes (e.g., transpose(2, 0, 1)).
    Use swapaxes() when you want a simple two-axis switch.

"""

# ########################--- concatenate()&hstack()&vstack() ---##########################
"""
np.concatenate() – General Purpose Join
Syntax:
    np.concatenate((a1, a2, ...), axis=0)
Key Points:
    Joins arrays along an existing axis.
    You choose the axis (0, 1, etc.).
    Requires:Same shape except in the concatenating axis.
    Arrays must be at least 1D.
"""
"""
np.hstack() – Horizontal Stack
Syntax:
    np.hstack((a1, a2, ...))
Key Points:
    Stacks arrays horizontally (side by side).
    Works on 1D or 2D arrays.
    For 2D: joins columns (axis=1).
    similar to  np.concatenate((a1, a2, ...), axis=1)  Note:Dimensions of matrices should be atleast one 1D
    Requires: Same number of rows (shape[0]).
"""
"""
np.vstack() – Vertical Stack
Syntax:
    np.vstack((a1, a2, ...))
Key Points:
    Stacks arrays vertically (row-wise).
    For 2D: stacks along axis=0 (adds new rows).
    similar to  np.concatenate((a1, a2, ...), axis=0) Note:Dimensions of matrices should be atleast one 1D
    Requires: Same number of columns (shape[1]).
"""
# a=np.array([1,2,3])
# b=np.array([4,5,6])
# print(np.concatenate((a,b)))
# print(np.concatenate((a,b),axis=0))
# print(np.concatenate((a,b),axis=1))
# print(np.hstack((a,b)))
# print(np.vstack((a,b)))


# a=np.array([[1,2,3]])
# b=np.array([[4,5,6]])
# print(np.concatenate((a,b)))
# print(np.concatenate((a,b),axis=0))
# print(np.concatenate((a,b),axis=1))
# print(np.hstack((a,b)))
# print(np.vstack((a,b)))


# a=np.array([[1,2,3],[4,5,6]])
# b=np.array([[6,5,4],[3,2,1]])
# print(np.concatenate((a,b)))
# print(np.concatenate((a,b),axis=0))
# print(np.concatenate((a,b),axis=1))
# print(np.hstack((a,b)))
# print(np.vstack((a,b)))

# a=[[[1,2,3]],[[1,2,3]]]
# print(np.vstack(a))
# print(np.hstack(a))
# print(np.concatenate(a))
# print(np.concatenate(a,axis=1))

"""
Differences Between hstack, vstack, and concatenate

    Feature	            hstack	        vstack	            concatenate
    Axis Used	    axis=1 for 2D	    axis=0 for 2D	        You specify axis
    Adds Dimension?	✅ For 1D inputs	✅ For 1D inputs     	❌ Only joins along existing axis
    Must Match  	Rows (shape[0]) 	Columns (shape[1])  	Shape must match in all other dims
    Works on 1D?	✅ Yes	            ✅ Yes	                ❌ No (only 2D and above)
    Use Case	    Add columns	        Add rows            	Flexible for multi-axis joining
"""

# ########################--- split()&hsplit()&vsplit() ---##########################

"""
1. np.split() – General Purpose Split
syntax:np.split(array, indices_or_sections, axis=0)
Key Points:
    Splits an array into equal or specified sections.
    You must specify how many parts or at which indices to split.
    Can work along any axis (default = axis=0).
    Raises an error if the array cannot be evenly split (unless you give explicit indices).
"""
"""
2. np.hsplit() – Horizontal Split
Syntax:
    np.hsplit(array, sections)
Key Points:
    Splits along columns (axis=1) for 2D arrays.
    Equivalent to np.split(array, sections, axis=1).
    Only works on 2D arrays or higher.
    Shape[1] (number of columns) must be divisible by sections.
"""
"""
3. np.vsplit() – Vertical Split
Syntax:
    np.vsplit(array, sections)
Key Points:
    Splits along rows (axis=0) for 2D arrays.
    Equivalent to np.split(array, sections, axis=0).
    Only works on 2D arrays or higher.
    Shape[0] (number of rows) must be divisible by sections.
"""
# a=np.array([1,2,3,4,5,6,7,8,9])
# print(np.split(a,3))  # it divided into 3 equal length arrays
#
# a=np.array([1,2,3,4,5,6,7,8])
# # print(np.split(a,3)) #array should be evenly split
# print(np.split(a,[2,5])) #it divided the array at indices 2 and 5

# a=np.array([[1,2,3,4],[5,6,7,8],[2,3,1,4],[6,8,3,1]])
# print(np.split(a,2))
# print(np.split(a,2,axis=0))
# print(np.split(a,2,axis=1))
# print(np.hsplit(a,2)) #similar to  split function at axis=1
# print(np.vsplit(a,2)) #similar to split function at axis=0

# print(np.split(a,[1,3]))
# print(np.split(a,[1,3],axis=1))
# print(np.hsplit(a,[1,3]))
# print(np.vsplit(a,[1,3]))


