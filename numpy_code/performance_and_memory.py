"""
Here's a clear comparison between NumPy's ndarray and Python's built-in list, focusing on performance and memory usage—key concepts for AIML tasks:

🔹 1. Performance
Operation	           Python List	                   NumPy ndarray
Element-wise ops	Slow (needs loops)      	Fast (vectorized operations)
Broadcasting	    Not supported...	        Supported
Matrix operations	Manual (with loops)	        Built-in (e.g., @, dot)
Speed	            Slower	                    Up to 50x faster (for large arrays)

✅ Why? NumPy uses C-optimized code under the hood, avoiding Python loops.

🔹 2. Memory Usage
Aspect	               Python List	                       NumPy ndarray
Storage type     	Objects (pointers)	            Contiguous block of memory
Overhead	        Higher (due to pointers)	    Lower (fixed-size elements)
Memory per item  	~28 bytes for an integer    	~4 bytes (int32)

✅ Why? Lists store references to objects, while ndarray stores raw data of a fixed type in contiguous memory.

🔹 3. Use Case for AIML
Task	                               Recommended
Image/Matrix/Data Processing        	ndarray
Simple dynamic containers	            list
Efficient ML model inputs	            ndarray

✅ Summary:
Feature         	list	                 ndarray
Speed          	❌ Slower	                ✅ Faster
Memory	        ❌ Less efficient	        ✅ Efficient
Vector ops	    ❌ Manual	                ✅ Vectorized
AIML usage	    🔸 Limited	                ✅ Common/Best
"""

"""
The relationship between C and NumPy is strong and foundational — NumPy is built on top of C for performance. Here's how they relate:

--------------How C and NumPy Are Connected-----------
Aspect                      	Description
Backend Implementation      	Many of NumPy’s core operations (especially element-wise and matrix operations) are written in C for speed.
Performance                  	Python is slow by itself, but NumPy achieves near-C performance by calling compiled C functions under the hood.
Memory Model                   	NumPy arrays use a contiguous block of memory, just like arrays in C. This makes operations fast and efficient.
Interfacing with C	            You can write your own C functions and call them from Python using tools like Cython, ctypes, or CPython API, and use them with NumPy arrays.
BLAS/LAPACK bindings	        NumPy often links with optimized C libraries like BLAS or LAPACK for heavy linear algebra work.

🧠 Analogy:
Think of NumPy as a Python wrapper around a C engine. You get Python’s simplicity, but C’s speed underneath.

✅ Example:
import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
c = a + b  # This is performed using C-level operations
Although it looks like a Python operation, the addition a + b is not done by the Python interpreter, but by fast C code.
"""


import numpy as np
###############----- performance -----#############

###########-element wise

#--python list
import time
l=list(range(100000000))
s=time.time()
res=[i+5 for i in l]
e=time.time()
print(e-s)

#--numpy arrays
import time
arr=np.arange(100000000)
s=time.time()
arr_res=arr+5
e=time.time()
print(e-s)

"""
Why is NumPy faster?
     1.It performs the operation in compiled C code behind the scenes.
     2.Avoids the Python interpreter loop.
     3.Works on raw memory blocks directly.
"""