import numpy as np
from sympy.codegen.fnodes import dimension

####################------ element-wise-operations ------#####################
"""
operations
1.arithmetic
2.comparison
3.logical
4.bitwise
5.universal functions(ufuncs)
6.rounding
7.clipping
"""

##########--- 1.arithmetic ---##########

# arr1=np.array([[1,2,3],[4,5,6]])
# arr2=np.array([[4,6,5],[2,1,3]])

# print('add:',arr1+arr2)
# print('subtract:',arr1-arr2)
# print('multiply:',arr1*arr2)
# print('divide:',arr1/arr2)
# print('floor:',arr1//arr2)
# print('mod:',arr1%arr2)
# print('power:',arr1**arr2)

## another way

# print('add:',np.add(arr1,arr2))
# print('subtract:',np.subtract(arr1,arr2))
# print('multiply:',np.multiply(arr1,arr2))
# print('divide:',np.divide(arr1,arr2))
# print('floor:',np.floor_divide(arr1,arr2))
# print('mod:',np.mod(arr1,arr2))
# print('floor & mod:',np.divmod(arr1,arr2))
# print('power:',np.power(arr1,arr2))

# print(np.floor(2.9))
# print(np.floor([1.8,2.3,4.5]))


# arr1=[[1,2,3]]
# arr2=[[1,2],[3,4],[4,5]]
# print(np.dot(arr1,arr2))
# print(np.matmul(arr1,arr2))

##########--- 2.comparison ---##########

arr1=np.array([[1,2,3],[4,5,6]])
arr2=np.array([[4,6,5],[9,1,8]])

# print(arr1==arr2)
# print(arr1!=arr2)
# print(arr1<arr2)
# print(arr1>arr2)
# print(arr1<=arr2)
# print(arr1>=arr2)

# print(arr1[arr1==arr2])

##in,not in,is,is not  will not go elementwise operations
# arr3=arr1
# arr4=np.array([1,2,3])
# print(arr1 is arr2)     ##based on object address
# print(arr1 is arr3)
# print(arr1 is not arr2)
# print(arr1 is not arr3)
# print(arr4 in arr1)
# print(arr4 not in arr1)

##in, not in operations can be done element wise using isin

##arr1 in arr2
# print(np.isin(arr1,arr2))
##arr2 in arr1
# print(np.isin(arr2,arr1))
##arr1 not in arr2
# print(~np.isin(arr1,arr2))
##arr2 not in arr1
# print(~np.isin(arr2,arr1))
# print(~True)
# print(~False)


##########--- 3.logical ---##########

# x = np.array([True, False, True])
# y = np.array([False, False, True])
#
# print(np.logical_and(x, y))
# print(np.logical_or(x, y))
# print(np.logical_not(x))



##########--- 4.bitwise ---##########

# a = np.array([1, 2, 3])
# b = np.array([4, 5, 6])

# print(np.bitwise_and(a, b))
# print(np.bitwise_or(a, b))
# print(np.bitwise_xor(a, b))
# print(np.invert(a))
# print(~2)
# print(~True)
# print(~False)



##########--- 5.universal functions ---##########

# a = np.array([0, np.pi/2, np.pi])
#
# print(np.sin(a))                             # [0. 1. 0.]
# print(np.cos(a))                             # [ 1.  0. -1.]
# print(np.exp(a))                             # [1. 1.648... 23.140...]
# print(np.sqrt([1, 4, 9]))                    # [1. 2. 3.]
# print(np.log([1, np.e, np.e**2]))            # [0. 1. 2.]


## when you see tiny values like 1e-16, you can usually treat them as zero.
"""[0.0000000e+00 1.0000000e+00 1.2246468e-16] it cna be treated as [0,1,0]"""
##output of trignometry functions will not be what we expect



##########--- 6.rounding ---##########

# a = np.array([1.2, 2.5, 3.7])

# print(np.round(a))   ## [1. 2. 4.]
# print(np.floor(a))   ## [1. 2. 3.]
# print(np.ceil(a))    ## [2. 3. 4.]
# print(np.trunc(a))  #truncate of decimals

##########--- 7.clipping ---##########

# a = np.array([1, 5, 8, 10])
# print(np.clip(a, 3, 7))  # [3 5 7 7]
# a = np.array([1, 5, 8, 10,9,2])
# print(np.clip(a, 3, 7))
# a = np.array([2,1, 5, 8, 10,9,2])
# print(np.clip(a, 3, 7))
# a = np.array([10,2,1,3,4,5,6,8,10,9,2])
# print(np.clip(a, 3, 7))
"""
np.clip(a,3,7) means
     If a value < 3, set it to 3
     If a value > 7, set it to 7
     Otherwise, keep the original value
"""



####################------ Broadcasting ------#####################

"""
Broadcasting in NumPy is a powerful mechanism that allows operations between arrays of different shapes. 
It makes array computations more efficient and concise without the need for explicit looping or reshaping.

🔸 What is Broadcasting?
      Broadcasting describes how NumPy treats arrays with different shapes during arithmetic operations. 
      The smaller array is "broadcast" across the larger array so that they have compatible shapes.

🔹 Basic Rules of Broadcasting
      To determine if two arrays are compatible for broadcasting, 
      NumPy compares their shapes element-wise from the end (rightmost dimension):

      If the dimensions are equal, or
      One of the dimensions is 1
      ...then they are compatible.
     If the shapes are not compatible, NumPy raises a ValueError.
"""
"""
Row	  A Shape	     B Shape	     Result Shape   	Dim
1	(3, 1, 4)	    (1, 5, 1)	     (3, 5, 4)	         3D
2	(2, 1, 1)	    (2, 4, 3)	     (2, 4, 3)	         3D
3	(1, 3, 1, 5)	(2, 3, 7, 1)	 (2, 3, 7, 5)    	 4D
4	(6, 1, 1, 4)	(1, 7, 1, 1)	 (6, 7, 1, 4)    	 4D
5	(1, 2, 1, 3, 1)	(4, 1, 5, 1, 6)	 (4, 2, 5, 3, 6) 	 5D
6	(1, 1, 7, 1, 8)	(2, 3, 1, 9, 1)	 (2, 3, 7, 9, 8) 	 5D
7	(1, 5, 1)	    (7, 1, 3)	     (7, 5, 3)	         3D
8	(6, 1, 8, 1)	(6, 4, 1, 9)	 (6, 4, 8, 9)	     4D
9	(1, 1, 1, 1, 10)(5, 6, 7, 8, 1)	 (5, 6, 7, 8, 10)	 5D
10	(1, 1, 1, 1, 1)	(3, 4, 5, 6, 7)	 (3, 4, 5, 6, 7) 	 5D
11  (2, 1, 6, 1, 5)	(2, 1, 6, 4, 5)  (2, 1, 6, 4, 5)     5D
12  (2,3,1,2)        (3,1,2)         (2,3,1,2)           4D
13  (2,3,1,2)        (3,2,2)         (2,3,2,2)           4D
broadcasting fails here
  
1    (3, 1, 4)	      (1, 4, 5)         error
2    (4, 3, 1, 5)	  (2, 1, 7, 1)      error
3    (2, 1, 6, 4, 5)  (2, 1, 6, 4, 3)   error
"""
"""
1.scalar
2.row-wise
3.column-wise
"""

##########----- scalar -----##########

# A = np.array([[1, 2, 3],
#               [4, 5, 6]])      # shape (2, 3)
# print(A+10)
# print(A/10)
##########----- row-wise -----##########

# A = np.array([[1, 2, 3],
#               [4, 5, 6]])      # shape (2, 3)
#
# B = np.array([10, 20, 30])     # shape (3,)
# # B is broadcast to shape (2, 3) automatically
# # B = np.array([[10, 20, 30]])   # shape (1, 3)
# # # B is broadcast to shape (2, 3) automatically
# C = A + B
# print(C)
##########----- column-wise -----##########

# A = np.array([[1, 2, 3],
#               [4, 5, 6]])      # shape (2, 3)
#
# B = np.array([[10], [20]])     # shape (2,1)
# # B is broadcast to shape (2, 3) automatically
# C = A + B
# print(C)


# A=np.arange(1,7).reshape(3,1,2)
# B=np.arange(1,5).reshape(1,4,1)
# ## A is broadcast to shape (3,4,2) automatically
# ## B is broadcast to shape (3,4,2) automatically
# print(A+B) #rough book pg_no 3



#################################------ Aggregation functions along with axis wise operations ------##################################

"""
✅ Common  Aggregate Functions in NumPy
Function	        Description	                   Example Output (on 1D array)
np.sum()	    Sum of all elements             	np.sum([1, 2, 3]) → 6
np.mean()      	Mean (average)                  	np.mean([1, 2, 3]) → 2.0
np.median()     Median is the middle value          np.median([10, 7, 4, 3, 6]) → 6.0
                when the elements or array is sorted
np.percentile()
np.std()       	Standard deviation              	np.std([1, 2, 3]) → 0.816...
np.var()	    Variance	                        np.var([1, 2, 3]) → 0.666...
np.cov()        covariance
np.corrcoef()
np.min()	    Minimum element	                    np.min([1, 2, 3]) → 1
np.max()	    Maximum element	                    np.max([1, 2, 3]) → 3
np.argmin()	    Index of minimum element	        np.argmin([5, 1, 9]) → 1
np.argmax() 	Index of maximum element	        np.argmax([5, 1, 9]) → 2
np.cumsum()	    Cumulative sum                  	np.cumsum([1, 2, 3]) → [1 3 6]
np.cumprod()	Cumulative product	                np.cumprod([1, 2, 3]) → [1 2 6]
"""
import numpy as np

###--- np.sum ---###

"""
✅ np.sum() — Overview
    Computes the sum of elements in an array.
    You can control which axis the sum happens over.
    Syntax: np.sum(array, axis=None, keepdims=False)
"""

##1D array
# a = np.array([1, 2, 3, 4])
# print(np.sum(a))             # ➜ 10
# print(np.sum(a,keepdims=True))

##2D array
# b = np.array([[1, 2],
#               [3, 4]])
# print(np.sum(b))  # ➜ 10 (all elements)
# print(np.sum(b, axis=0))  # ➜ [4 6] (column-wise: 1+3, 2+4)
# print(np.sum(b, axis=1))  # ➜ [3 7] (row-wise: 1+2, 3+4)
# print(np.sum(b, axis=1,keepdims=True))  # ➜ [[3], [7]]  (2x1 shape)

##3D array
# c = np.array([
#     [[1, 2], [3, 4]],
#     [[5, 6], [7, 8]]
# ])
# print(np.sum(c))                 # ➜ 36 (sum of all elements)
# print(np.sum(c, axis=0))         # ➜ shape (2, 2)
# print(np.sum(c, axis=1))         # ➜ shape (2, 2)
# print(np.sum(c, axis=2))         # ➜ shape (2, 2)
# print(np.sum(c, axis=2,keepdims=True))


###--- np.mean ---###
"""
✅ np.mean() — Overview
        Computes the arithmetic mean (average) of elements.
        Syntax: np.mean(array, axis=None, keepdims=False)
"""

# ##1D Array
# a = np.array([1, 2, 3, 4])
# print(np.mean(a))                 # ➜ 2.5
# print(np.mean(a,keepdims=True))   # ➜ [2.5]
# ##(1 + 2 + 3 + 4) / 4 = 2.5

##2D Array
# b = np.array([[1, 2],
#               [3, 4]])
#
# print(np.mean(b))             # ➜ 2.5 (all elements)
# print(np.mean(b, axis=0))     # ➜ [2. 3.] (column-wise: [1+3]/2, [2+4]/2)
# print(np.mean(b, axis=1))     # ➜ [1.5 3.5] (row-wise: [1+2]/2, [3+4]/2)
# print(np.mean(b, axis=1,keepdims=True))

##3D Array
# c = np.array([
#     [[1, 2], [3, 4]],
#     [[5, 6], [7, 8]]
# ])
# ##Shape: (2, 2, 2)
#
# print(np.mean(c))                 # ➜ 4.5 (all 8 elements)
# print(np.mean(c, axis=0))         # ➜ shape (2, 2)
# print(np.mean(c, axis=1))         # ➜ shape (2, 2)
# print(np.mean(c, axis=2))         # ➜ shape (2, 2)
# print(np.mean(c, axis=2,keepdims=True))
#np.mean(c, axis=0)
# [[(1+5)/2, (2+6)/2], [(3+7)/2, (4+8)/2]] ➜ [[3. 4.], [5. 6.]]


###--- np.median ---###
"""
✅ np.median() — Overview
    Returns the median (middle value) of the elements.
    If even number of elements, returns the average of the two middle values.
    Syntax: np.median(array, axis=None, keepdims=False)
"""


# ##1D Array
#
# a = np.array([7, 2, 1, 6])
# print(np.median(a))   # ➜ 4.0
# print(np.median(a,keepdims=True))
## Sorted: [1, 2, 6, 7] → middle two = 2 and 6 → (2+6)/2 = 4.0

##2D Array

# b = np.array([[1, 3],
#               [5, 7]])
# print(np.median(b))             # ➜ 4.0 (all elements)
# print(np.median(b, axis=0))     # ➜ [3. 5.] (col-wise: medians of [1,5] and [3,7])
# print(np.median(b, axis=0,keepdims=True))
# print(np.median(b, axis=1))     # ➜ [2. 6.] (row-wise: medians of [1,3] and [5,7])
# print(np.median(b, axis=1,keepdims=True))

# ##3D Array
#
# c = np.array([
#     [[1, 8], [2, 9]],
#     [[3, 6], [4, 7]],
#     [[2, 4], [1, 6]]
# ])
# ##Shape: (2, 2, 2)
#
# print(np.median(c))                 # ➜ 4.5 (median of all 8 elements)
# print(np.median(c, axis=0))         # ➜ shape (2, 2)
# print(np.median(c, axis=1))         # ➜ shape (2, 2)
# print(np.median(c, axis=2))         # ➜ shape (2, 2)


###--- np.percentile() ---###

"""
✅ np.percentile() — Overview
    Returns the value below which a given percentage of observations fall.
    Syntax:np.percentile(array, q, axis=None, keepdims=False)
    q: Percentile (0–100) or a list of percentiles
Note:Even if you pass an unsorted array, NumPy will sort it first (in memory, not in-place) 
     to compute percentiles accurately.
     np.percentile() is based on the position (index) in the sorted array
Formula for Percentile Position (Linear Interpolation Method):
        index = (q / 100) * (N - 1)
        Where:
            q = desired percentile (e.g., 25 for 25th percentile)
            N = number of elements in the array
"""

##1D Array

# a = np.array([10, 20, 30, 40, 50])
#
# print(np.percentile(a, 50))     # ➜ 30.0 (median)
# print(np.percentile(a, 25))     # ➜ 20.0
# print(np.percentile(a, [25, 50, 75]))  # ➜ [20. 30. 40.]

# a = np.array([30, 40, 50, 10, 20])
#
# print(np.percentile(a, 50))     # ➜ 30.0 (median)
# print(np.percentile(a, 25))     # ➜ 20.0
# print(np.percentile(a, [25, 50, 75]))  # ➜ [20. 30. 40.]

# a = np.array([8, 27, 36, 68, 77])
#
# print(np.percentile(a, 50))     # ➜ 30.0 (median)
# print(np.percentile(a, 25))     # ➜ 20.0
# print(np.percentile(a, [25, 50, 75]))  # ➜ [20. 30. 40.]
# print(np.percentile(a,20))  #rough_book pg no 4_B
##output of both codes is same
##2D Array
# b = np.array([[10, 30],
#               [20, 40]])
# #
# print(np.percentile(b, 50))             # ➜ 25.0 (all elements)
# print(np.percentile(b, 50, axis=0))     # ➜ [15. 35.] (column-wise medians)
# print(np.percentile(b, 50, axis=1))     # ➜ [20. 30.] (row-wise medians)
# print(np.percentile(b, [0,25,50,75,100], axis=0))
# print(np.percentile(b, [0,25,50,75,100], axis=0,keepdims=True))

# b = np.array([[10, 40],
#               [20, 30]])
# print(np.percentile(b, 50))
# # print(np.percentile(b, [0,25,50,75,100], axis=0))
# ##3D Array

# c = np.array([
#     [[10, 20], [30, 40]],
#     [[50, 60], [70, 80]]
# ])
# ##Shape: (2, 2, 2)
#
# print(np.percentile(c, 50))                 # ➜ 45.0 (median of all 8 values)
# print(np.percentile(c, 50, axis=0))         # ➜ shape (2, 2)
# print(np.percentile(c, 50, axis=1))         # ➜ shape (2, 2)
# print(np.percentile(c, 50, axis=2))         # ➜ shape (2, 2)
# print(np.percentile(c, [20,30,40,50,60,70,80,90]))


###--- np.var() ---###
"""
np.var() — Overview
    Computes the variance: the average of squared deviations from the mean.
Syntax:
    np.var(array, axis=None, ddof=0, keepdims=False)
    Use ddof=1 for sample variance
    Default (ddof=0) is population variance.
"""
##1D Array

# a = np.array([10, 20, 30, 40])
# print(np.var(a))         # ➜ 125.0
# 🧠 Calculation:
# Mean = 25
# Squared deviations = [(10−25)² + (20−25)² + ...] = 500
# Variance = 500 / 4 = 125.0
# print(np.var(a,ddof=1))

##2D Array
# b = np.array([[1, 2],
#               [3, 4]])
#
# print(np.var(b))             # ➜ 1.25 (entire array)
# print(np.var(b, axis=0))     # ➜ [1. 1.] (column-wise)
# print(np.var(b, axis=1))     # ➜ [0.25 0.25] (row-wise)
# print(np.var(b, axis=0,ddof=1))

##3D Array
# c = np.array([
#     [[1, 2], [3, 4]],
#     [[5, 6], [7, 8]]
# ])
# Shape: (2, 2, 2)
# print(np.var(c))                 # ➜ 5.25 (entire array)
# print(np.var(c, axis=0))         # ➜ shape (2, 2)
# print(np.var(c, axis=1))         # ➜ shape (2, 2)
# print(np.var(c, axis=2))         # ➜ shape (2, 2)
# print(np.var(c, axis=0,ddof=1))
###--- np.std() ---###

"""
✅ np.std() — Overview
    Computes the standard deviation, a measure of spread or dispersion from the mean.
Syntax:
    np.std(array, axis=None, ddof=0, keepdims=False)
Default is population standard deviation (use ddof=1 for sample). formulas in note book  numpy part pg_no 2

formulas:
   2. Standard Deviation
        📌 Population Std:
                Std(X) = √[ (1/n) * Σ (xᵢ - μ)² ]
        📌 Sample Std:
                Std(X) = √[ (1/(n - 1)) * Σ (xᵢ - x̄)² ]

"""
##1D Array
# a = np.array([10, 20, 30, 40])
# Mean = 25
# Variance = mean of squared differences = 125
# √125 = 11.18
# print(np.std(a))         # ➜ 11.1803

# print(np.std(a,ddof=1))
##2D Array
# b = np.array([[1, 2],
#               [3, 4]])

# print(np.std(b))             # ➜ 1.118 (entire array)
# print(np.std(b, axis=0))     # ➜ [1. 1.] (column-wise)
# print(np.std(b, axis=1))     # ➜ [0.5 0.5] (row-wise)
# print(np.std(b, axis=1,ddof=1))

###--- np.cov() ---###
"""
np.cov() is used to calculate the covariance matrix of one or more datasets.
📌 Syntax:
        np.cov(m, y=None, rowvar=True, bias=False, ddof=None)
        Key Parameters:
        Parameter	        Meaning
          m         	array-like input, 1D or 2D
          y	            optional second array
          rowvar    	If True (default), each row is a variable. If False, each column is a variable
          bias	        If True, use population covariance (divides by n)
          ddof	        Overrides bias. ddof=1 → sample; ddof=0 → population
np.cov(x,y)=
[ cov(x,x) cov(x,y)
  cov(y,x) cov(y,y) ]
Note: cov(x,y)=cov(y,x)
      cov(x, x) =  variance of x
      cov(y, y) = variance of y
      cov(x, y) = covariance between x and y
      
By default, np.cov() uses sample covariance (divides by n-1)     formulas in note book  numpy part pg_no 2
If you want population covariance, use np.cov(x, y, bias=True)

1. Positive Covariance
    When two variables increase or decrease together, their covariance is positive.
    Example:
        As x increases, y also increases.
        As x decreases, y also decreases.
    Cov(x,y)>0
2. Negative Covariance
    When one variable increases and the other decreases, their covariance is negative.
    Example:
        As x increases, y decreases.
        As x decreases, y increases.
    Cov(x,y)<0
3. Zero Covariance
    No linear relationship between the two variables. Changes in x do not predict changes in y.
    a=output cn be zero or approximately zero
    Cov(x,y)=0
⚠️ Note: Zero covariance does not mean the variables are independent — it only means no linear relationship.

formulas:
    3. Covariance
        📌 Population Covariance:
                Cov(X, Y) = (1/n) * Σ (xᵢ - μₓ)(yᵢ - μᵧ)
        📌 Sample Covariance:
                Cov(X, Y) = (1/(n - 1)) * Σ (xᵢ - x̄)(yᵢ - ȳ)

"""
# x = np.array([1, 2, 3,4,5,6])
# y = np.array([3,6,9,12,13,15])
#
# cov_matrix = np.cov(x, y)
# print(cov_matrix)
#
# examples = [
#     ("Positive", [1, 2, 3, 4, 5], [2, 4, 6, 8, 10]),
#     ("Negative", [1, 2, 3, 4, 5], [10, 8, 6, 4, 2]),
#     ("Zero",     [1, 2, 3, 4, 5], [7, 3, 9, 1, 8]),
# ]
#
# for label, x, y in examples:
#     cov = np.cov(x, y)[0, 1]
#     print(f"{label} covariance: {cov:.2f}")

###--- np.corrcoef() /correlation coefficient ---###

"""
✅ np.corrcoef() — Overview
    Computes the Pearson correlation coefficient matrix.
    Measures the linear relationship between two variables.
Syntax:
    np.corrcoef(x, y=None, rowvar=True)
🎯 Output
Returns a matrix where:
    1 on the diagonal (perfect correlation with itself)
    r in off-diagonals (correlation between variables)
"""
# x = np.array([1, 2, 3, 4])
# y = np.array([2, 4, 6, 8])
# c_v=np.cov(x,x)
# # print(c_v)
# # print(np.var(x,ddof=1))
# s_x=np.std(x,ddof=1)
# # print(s_x)
# s_y=np.std(y,ddof=1)
# # print(s_y)
# print(c_v[0,1])
# print(c_v[0,1]/(s_x*s_y))     #manual way to find out corrcoef
# print(np.corrcoef(x,y))


###--- np.min() ---###

"""
✅ np.min() — Overview
Returns the minimum value in an array.
Syntax:
        np.min(array, axis=None, keepdims=False)
"""
##1D Array
# a = np.array([5, 2, 8, 1, 9])
# print(np.min(a))         # ➜ 1
#
# ##2D Array
# b = np.array([[3, 7],
#               [1, 4]])
#
# print(np.min(b))             # ➜ 1 (entire array)
# print(np.min(b, axis=0))     # ➜ [1 4] (column-wise)
# print(np.min(b, axis=1))     # ➜ [3 1] (row-wise)
# print(np.min(b,axis=1,keepdims=True))
#
# ##3D Array
#
# c = np.array([
#     [[5, 2], [9, 8]],
#     [[1, 6], [7, 3]]
# ])
# Shape: (2, 2, 2)
# print(np.min(c))             # ➜ 1 (entire array)
# print(np.min(c, axis=0))     # ➜ shape (2, 2)
# print(np.min(c, axis=1))     # ➜ shape (2, 2)
# print(np.min(c, axis=2))     # ➜ shape (2, 2)
# print(np.min(c, axis=0,keepdims=True))


###--- np.max() ---###
"""
✅ np.max() — Overview
Returns the maximum value in an array.
Syntax:
        np.max(array, axis=None, keepdims=False)
"""
# ##2D Array
# b = np.array([[3, 7],
#               [1, 4]])
#
# print(np.max(b))             # ➜ 7 (entire array)
# print(np.max(b, axis=0))     # ➜ [3 7] (column-wise)
# print(np.max(b, axis=1))     # ➜ [7 4] (row-wise)
# print(np.max(b,axis=1,keepdims=True)) # [[7] [4]]


###--- np.argmin() ---###

"""
✅ np.argmin() — Overview
    Returns the index of the minimum value in the array.
Syntax:
    np.argmin(array, axis=None)
    If no axis is given, returns the index in flattened (1D) array.
"""

##2D Array
# b = np.array([[3, 7],
#               [1, 4],
#               [8, 0]])
#
# print(np.argmin(b))
# print(np.argmin(b, axis=0))
# print(np.argmin(b, axis=1))
# print(np.argmin(b,axis=1,keepdims=True))


###--- np.argmax() ---###

"""
✅ np.argmax() — Overview
    Returns the index of the maximum value in the array.
Syntax:
    np.argmax(array, axis=None)
    If no axis is given, returns the index in flattened (1D) array.
"""

# ##2D Array
# b = np.array([[3, 7],
#               [1, 4],
#               [8, 0]])
#
# print(np.argmax(b))
# print(np.argmax(b, axis=0))
# print(np.argmax(b, axis=1))
# print(np.argmax(b,axis=1,keepdims=True))


###--- np.cumsum() ---###

"""
✅ np.cumsum() — Overview
    Returns the cumulative sum of array elements.
    Each element in the output is the sum of all previous elements + itself.
Syntax:
    np.cumsum(array, axis=None, dtype=None)
    Default: works on the flattened array
"""

##2D Array
# b = np.array([[3, 7],
#               [1, 4],
#               [8, 2]])
#
# print(np.cumsum(b))
# print(np.cumsum(b, axis=0))
# print(np.cumsum(b, axis=1))

###--- np.cumprod() ---###

"""
✅ np.cumsum() — Overview
    Returns the cumulative product of array elements.
    Each element in the output is the product of all previous elements + itself.
Syntax:
    np.cumprod(array, axis=None, dtype=None)
    Default: works on the flattened array
"""

# ##2D Array
# b = np.array([[3, 7],
#               [2, 4],
#               [8, 2]])
#
# print(np.cumprod(b))
# print(np.cumprod(b, axis=0))
# print(np.cumprod(b, axis=1))
