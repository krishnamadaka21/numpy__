"""
📚 Topics to Cover in Array Creation
        Topic           	     Description	                                                Must-learn
    np.array()	                Create array from list/tuple	                                    ✅
    np.zeros(), np.ones()	    Arrays filled with 0 or 1 (for any dimension matrix)                ✅
    np.full()	                Array filled with a given value	(for any dimension matrix)          ✅
    np.arange()         	    Sequence-based array (like Python range)	                        ✅
    np.linspace()	            Evenly spaced values between start and stop	                        ✅
    np.random.rand() / randn()	Random arrays (uniform/normal)	                                    ✅
    np.eye()                	Identity matrix	(for any 2 dimension matrix only)                   ✅
    np.identity()               Identity matrix	(for any 2 dimension matrix only)                   ✅
    np.empty()	                Uninitialized array	                                                ✅
    np.reshape(), np.ravel()	Reshaping arrays	                                                ✅
    np.newaxis,np.expand_dims()	Adding new dimensions                                           	✅
    np.tile(), np.repeat()	    Repeating arrays                                                	✅
    From external sources	    np.fromfunction(), np.fromiter()                                	🔁 (optional, advanced)
    dtype control           	Float, int, bool, object arrays                                 	✅
"""

import numpy as np

###--- np.array() ---###
# l=[1,2,3]
# arr=np.array(l)
# t=(1,2,3)
# arr1=np.array(t)
# arr2=np.array([1,2,3])
# print(type(l))
# print(type(arr))
# print(type(t))
# print(type(arr1))
# print(type(arr2))
# l=[[1,2,3,4],[5,6,7,8]]
# arr=np.array(l)
# t=((1,2,3,4),(5,6,7,8))
# arr1=np.array(t)
# arr2=np.array([[1,2,3],[4,5,6]],dtype='float32')
# print(type(arr2))
# print(arr,'\n',arr1,'\n',arr2)


###--- np.zeros() ---###
"""
syntax: np.zeros(shape, dtype=float)
        Creates an array filled with 0s, which is extremely useful in initialization tasks in ML/DL.
"""
# arr=np.zeros(3,dtype='int32')
# print(arr)
# arr=np.zeros(3,dtype=bool)
# print(arr)
# arr1=np.zeros((3,3))
# print(arr1)
# arr1=np.zeros([3,3])
# print(arr1)


###--- np.ones() ---###
"""
syntax: np.ones(shape, dtype=float)
        Creates an array filled with 1s, which is extremely useful in initialization tasks in ML/DL.
"""
# arr=np.ones(3,dtype='int32')
# print(arr)
# arr1=np.ones((3,3),dtype='float64')
# print(arr1)
# arr1=np.ones([3,3])
# print(arr1)


###--- np.full() ---###

"""
syntax: np.full(shape, fill_value, dtype=None)
        Creates a NumPy array of a given shape, filled with a specific value.
        ✅ Useful in AIML for padding, initial weights, masking, or setting default values.
"""

# arr=np.full(3,8)
# print(arr)
# arr1=np.full((3,3),3)
# print(arr1)
# arr1=np.full([3,3],4,dtype='int64')
# print(arr1)




###--- np.arange() ---###

"""
syntax:np.arange(start,stop,step, dtype=None)
       Returns evenly spaced values within a given range (similar to Python’s range()) but returns a NumPy array.
"""
# arr=np.arange(1,20,5,dtype='int32')
# print(arr)
# arr1=np.arange(20)
# print(arr1)
# arr=np.arange(1,21).reshape(4,5)
# print(arr)
# print(list(range(1,10,2)))
# print(list(range(1,10,0.5)))
# arr=np.arange(1,10,0.5)
# print(arr)


###--- np.linspace() ---###

"""
syntax:np.linspace(start, stop, num=50, endpoint=True, dtype=None)
       Returns evenly spaced num values between start and stop, including the stop by default.
       Unlike np.arange(), which uses step size, np.linspace() uses number of elements
       if endpoint=True
            linspace is based on (stop-start)/(num-1)  
       if endpoint=False
            linspace is based on (stop-start)/num
"""

# arr=np.linspace(1,20,5)
# print(arr)
# arr=np.linspace(1,20,5,endpoint=False)
# print(arr)
# arr=np.linspace(1,20,5,endpoint=False,retstep=True)
# print(arr)
# arr=np.linspace(0,20,5,endpoint=True,retstep=True,dtype='int32')
# print(arr)
# arr=np.linspace(1,20,5,endpoint=True,retstep=True,dtype='float32')
# print(arr)
# arr=np.linspace(1,20,5,retstep=True,dtype='int32')
# print(arr)



###--- np.logspace() ---###

"""
syntax:np.logspace(start, stop, num=50, endpoint=True, base=10.0)
The output of np.logspace() is the base raised to the power of each element from np.linspace().
"""
# arr=np.logspace(0,2,3,base=10)
# print("logspace:",arr)
# arr1=np.linspace(0,2,3)
# print("10**linspace:",10**arr1)


###--- np.random ---###
"""np.random methods are in numpy_random.py """


###--- np.identity() ---###
"""
syntax: np.identity(n, dtype=None)
    Creates a square 2D identity matrix of shape (n, n) — 1s on the main diagonal, 0s elsewhere.
    ✅ Similar to np.eye(n)
    ❌ No option for non-square matrices (no M argument like np.eye).
only for 2D square matrix
"""
# arr=np.identity(3)
# print(arr)
# arr=np.identity(4,dtype='int32')
# print(arr)
###--- np.eye() ---###
"""
syntax: np.eye(N, M=None, k=0, dtype=float)
possible for any 2D matrix(square or rectangle matrices)
"""
# arr=np.eye(3)
# print(arr)
# arr=np.eye(3,4)
# print(arr)
# arr=np.eye(3,k=-1)
# print(arr)
# arr=np.eye(3,k=1,dtype='int32')
# print(arr)
# arr=np.eye(4,5,k=2)
# print(arr)


"""
syntax:np.empty(shape, dtype=float)
       Creates a new array of the given shape and dtype without initializing its values.
⚠️ The array contains random garbage values that were already present in memory — NOT zeros or NaNs.

✅ Why Use np.empty() in AIML?
        Performance boost when you know you'll overwrite all elements later.
        Used in low-level DL libraries, image processing, or tensor preallocation.
"""
#1D Array
# a = np.empty(5)
# print(a)
#Output (example):
#[1.222e+34 0.000e+00 3.400e+38 ...]  # Garbage values
#🧠 Use Case in AIML:
#       Prepare a vector for custom initialization (e.g., weight initialization in deep learning).

#2D Array
# b = np.empty((2, 3))
# print(b)
#Output (example):
#[[1.1e+34 0.0e+00 1.5e+20]
 #[3.2e+10 2.3e+12 9.9e+09]]
#🧠 Used when you want to manually fill a dataset or perform in-place updates later.

#3D Array

# c = np.empty((2, 2, 2))
# print(c)
# Output (example):
# [[[1.2e+12 4.0e+09]
#   [2.0e+01 0.0e+00]]

 # [[5.0e+11 2.3e+12]
 #  [7.4e+03 3.5e+02]]]
# 🧠 AIML Use Case:
#       Preallocate memory for a batch of tensors (like images or time-series data) that will be filled later.

"""
🔍 Summary
Shape	    Code        	Notes
1D	    np.empty(5)     	Uninitialized 1D vector
2D	    np.empty((3, 4))	Dataset-like matrix (to fill later)
3D	    np.empty((2, 3, 3))	Tensor for batch/image processing

⚠️ Warning
Don't use .empty() if you want:
Zero-initialized values → use np.zeros()
Safe values → use np.full() or np.ones()
"""
###--- np.reshape() ---###
a=np.array([[[1,2,3],[4,5,6]],[[6,5,4],[1,2,3]]])
print(np.reshape(a,(-1,6)))