import math

import numpy as np
# most of linear algebra operations in linalg package
"""
in NumPy, most of the core linear algebra operations are found in the numpy.linalg package.
Here’s a curated list of the most important linalg functions for you as an AIML student,
 with a short explanation of each:

✅ Essential numpy.linalg Functions
Function	                     Description	                   AIML Use
np.linalg.inv(A)	        Inverse of matrix A         	     Solve equations, regularization
np.linalg.det(A)	        Determinant of A	                 Matrix invertibility
np.linalg.matrix_rank(A)	Rank of A	                         Check info/dimensionality
np.linalg.norm(x)	        Vector/matrix norm	                 Regularization, similarity
np.linalg.solve(A, b)   	Solve system Ax = b         	     ML optimization
np.linalg.eig(A)        	Eigenvalues & eigenvectors  	     PCA, feature extraction
np.linalg.svd(A)	        Singular Value Decomposition	     Dimensionality reduction
np.linalg.qr(A)	            QR decomposition	                 Least squares, stability
np.linalg.cholesky(A)	    Cholesky decomposition      	     Faster solution for symmetric matrices
np.linalg.pinv(A)	        Pseudo-inverse of matrix	         Moore–Penrose inverse (non-invertible A)
np.trace(A)	                Sum of diagonal elements	         Used in variance/covariance ops
np.dot(A, B)	            Matrix multiplication	             ML model layers, projections
np.matmul(A, B)	            Preferred over dot() for >2D arrays	 Tensor ops in deep learning
"""
##################----- vectors and matrices -----##################
"""
✅ 1. Vectors and Matrices
Vector → 1D array (shape: (n,))
→ Used to represent data points, weights, features

Matrix → 2D array (shape: (m, n))
→ Used to hold datasets, weights, transformations
"""
#
# v = np.array([1, 2, 3])          # Vector
# M = np.array([[1, 2], [3, 4]])   # Matrix

#######Operations on Vectors and Matrices
#
#  # Vector dot product
# v1 = np.array([1, 2, 3])
# v2 = np.array([3, 4, 2])
# print(np.cross(v1,v2))
# print(np.dot(v1, v2))  # 1*3 + 2*4 + 3*2 = 17
#  #➤ Matrix multiplication:
#
# A = np.array([[1, 2], [3, 4]])
# B = np.array([[2, 0], [1, 2]])
# print(np.dot(A,B))
# print(np.matmul(A, B))
# print(A@B)
# print(np.trace(A))


##################----- Transpose and swapaxes-----##################
#references:numpy in python book(old one)

# v = np.array([1, 2, 3])          # Vector
# M = np.array([[1, 2], [3, 4]])   # Matrix
# v_m=np.array([[1,2,3]])          #2d vector matrix form
# print(v.T)
# print(M.T)
# print(v_m.T)
# print(M.transpose())
# print(np.transpose(M))
# mat=np.arange(24).reshape(2,3,4)
# print(mat)
# print(np.transpose(mat,axes=(0,2,1)).shape)
# print(np.swapaxes(mat,1,2)) # it can swap only two axes at atime


##################----- inv and det and rank -----##################
"""
Conditions for Inverse:
    Matrix must be square → shape (n, n)
    Matrix must be non-singular → det(A) ≠ 0
"""


# A = np.array([[1, 2],
#               [3, 4]])
# A_det=np.linalg.det(A)
# # print(A_det)
# A_inv = np.linalg.inv(A)
# # print(A_inv)
# adj=[[A[1,1],-A[0][1]],
#      [-A[1][0],A[0][0]]]
# # print(adj)
# a_inv_manual=adj/A_det
# print(a_inv_manual)

##--rank
# A = np.array([[1, 2],
#               [3, 4]])
# print(np.linalg.matrix_rank(A))  # Output: 2 → full rank

##################----- eigen values and eigen vectors -----##################
# import math
# A = np.array([[1, 2],
#               [3, 4]])
# eig_vals, eig_vecs = np.linalg.eig(A)
# print(eig_vals)
# print(eig_vecs)

"""
Eigenvalues:
[-0.37228132  5.37228132]

Eigenvectors:
[[-0.82456484 -0.41597356]
 [ 0.56576746 -0.90937671]]

Here:

    First eigenvalue: -0.37228132
    → eigenvector = first column = [-0.8245, 0.5657]^T

    Second eigenvalue: 5.37228132
    → eigenvector = second column = [-0.4159, -0.9093]^T
"""

##################----- linalg.norm -----##################
"""
np.linalg.norm(x, ord=None, axis=None, keepdims=False)
    x → input array
    ord → type of norm
        None or 'fro' → Frobenius norm (matrix) or 2-norm (vector)
        2 → Euclidean norm
        1 → L1 norm (Manhattan)
        np.inf → max norm
        axis → along which axis to compute (useful for batched norms)
        keepdims → keep reduced dimensions
"""
#######################---ord=None or 'fro'
# A = np.array([[1, 2],
#               [3, 4]])
#
# # Frobenius norm (default for matrices)
# print(np.linalg.norm(A))
# # → sqrt(1² + 2² + 3² + 4²) = √30

########################--- ord=2
####--- without axis
"""
Step 1: What does ord=2 mean for a matrix?

    For matrices:
        ‖A‖₂ = σ_max(A)
            = the largest singular value of A.

Step 2: Singular values from AᵀA

    Singular values σ are square roots of the eigenvalues of AᵀA.
    A = [[1, 2],    
         [3, 4]]
    Aᵀ = [[1, 3],
          [2, 4]]
    
    AᵀA = [[1, 3],
           [2, 4]] × [[1, 2],   
           [3, 4]]

        = [[10, 14],  
           [14, 20]]  

Step 3: Eigenvalues of AᵀA

    We solve det(AᵀA − λI) = 0:
            |10 − λ 14|
            |14 20 − λ|

            = (10 − λ)(20 − λ) − 14·14
            = 200 − 30λ + λ² − 196
            = λ² − 30λ + 4

        So:
            λ₁,₂ = (30 ± √(900 − 16)) / 2
                 = (30 ± √884) / 2
                 = (30 ± 29.73) / 2

            λ₁ ≈ 29.866
            λ₂ ≈ 0.134

Step 4: Singular values = √(eigenvalues)

        σ₁ = √29.866 ≈ 5.464
        σ₂ = √0.134 ≈ 0.366

Step 5: Spectral norm

        The 2-norm of A is the largest singular value:
        ‖A‖₂ = σ_max = 5.464
        
"""
# import numpy as np
# A = np.array([[1, 2],
#               [3, 4]])
# print(np.linalg.norm(A, 2))


####--- with axis
"""
Matrix Example

    A = [[1, 2],
         [3, 4]]

Case 1: np.linalg.norm(A, 2) (no axis)

        This is the spectral norm = largest singular value.
            ||A||₂ ≈ 5.464
            np.linalg.norm(A, 2)    
            # 5.464

Case 2: axis=0 (column-wise)

        Each column is treated as a vector.
        Column 1 = [1, 3] → sqrt(1² + 3²) = sqrt(10) ≈ 3.162
        Column 2 = [2, 4] → sqrt(2² + 4²) = sqrt(20) ≈ 4.472
        np.linalg.norm(A, ord=2, axis=0)
        # array([3.162, 4.472])

Case 3: axis=1 (row-wise)

        Each row is treated as a vector.
        Row 1 = [1, 2] → sqrt(1² + 2²) = sqrt(5) ≈ 2.236
        Row 2 = [3, 4] → sqrt(3² + 4²) = sqrt(25) = 5.0
        np.linalg.norm(A, ord=2, axis=1)
        # array([2.236, 5.0])

Summary for ord=2
    Case	                        Meaning	Result
    np.linalg.norm(A, 2)	        Spectral norm (largest singular)	5.464
    np.linalg.norm(A, 2, axis=0)	Column Euclidean norms	[3.162, 4.472]
    np.linalg.norm(A, 2, axis=1)	Row Euclidean norms	[2.236, 5.0]
    
✅ Conclusion

    ord=2 (with axis) = Euclidean norm along that axis.
    ord=None (with axis) = exact same thing.

⚠️ Difference only comes without axis:

    ord=2 → spectral norm (largest singular value).
    ord=None → Frobenius norm.    
"""
# A = np.array([[1, 2],
#               [3, 4]])
# print(np.linalg.norm(A, 2, axis=0))
# print(np.linalg.norm(A, 2, axis=1))

####################--- ord=1
####--- without axis
"""
Step 1: Definition

    For a matrix,
    ‖A‖₁ = maximum absolute column sum norm
    That means: 
        ‖A‖₁ = maxⱼ Σᵢ |aᵢⱼ|
    So:
        Take each column of A.
        Add up absolute values in that column.
        Pick the largest sum.

Step 2: Example

    Let
        A = [[1, 2],
             [3, 4]]
        
        Column 1 sum = |1| + |3| = 4
        Column 2 sum = |2| + |4| = 6

Step 3: Result

    ‖A‖₁ = max(4, 6) = 6


"""
# import numpy as np
#
# A = np.array([[1, 2],
#               [3, 4]])
#
# print(np.linalg.norm(A, 1))  # 6.0

####--- with axis

"""
Matrix Example

    A = [[1, 2],
         [3, 4]]

Case 1: np.linalg.norm(A, 1) (no axis)

    This is the matrix 1-norm = maximum absolute column sum.
        Column 1 sum = |1| + |3| = 4
        Column 2 sum = |2| + |4| = 6
        
        So, result = max(4, 6) = 6

    np.linalg.norm(A, 1)
    # 6.0

Case 2: axis=0 (column-wise)

    Each column is treated as a vector, and we compute its 1-norm = sum of absolute values.
    Column 1 = [1, 3] → |1| + |3| = 4
    Column 2 = [2, 4] → |2| + |4| = 6

    np.linalg.norm(A, ord=1, axis=0)
    # array([4, 6])

Case 3: axis=1 (row-wise)

    Each row is treated as a vector, and we compute its 1-norm.
    Row 1 = [1, 2] → |1| + |2| = 3
    Row 2 = [3, 4] → |3| + |4| = 7
    np.linalg.norm(A, ord=1, axis=1)
    # array([3, 7])

Summary for ord=1
    Case	                        Meaning	Result
    np.linalg.norm(A, 1)	        Matrix 1-norm (max column sum)	6.0
    np.linalg.norm(A, 1, axis=0)	Column 1-norms (sum abs values)	[4, 6]
    np.linalg.norm(A, 1, axis=1)	Row 1-norms (sum abs values)	[3, 7]
"""

# A = np.array([[1, 2],
#               [3, 4]])
# print(np.linalg.norm(A, 1))  # 6.0
# print(np.linalg.norm(A, 1,axis=0))
# print(np.linalg.norm(A, 1,axis=1))

########################--- ord=np.inf
####--- without axis
"""
Step 1: Definition

    For a matrix,
    ‖A‖∞ = maximum absolute row sum norm
    That means: 
        ‖A‖∞ = maxᵢ Σⱼ |aᵢⱼ|
    So:
        Take each row of A.
        Add up absolute values in that row.
        Pick the largest sum.

Step 2: Example
    
    Let 
        A = [[1, 2],
             [3, 4]]

        Row 1 sum = |1| + |2| = 3
        Row 2 sum = |3| + |4| = 7

Step 3: Result
    
    ‖A‖∞ = max(3, 7) = 7
"""
# import numpy as np
#
# A = np.array([[1, 2],
#               [3, 4]])
#
# print(np.linalg.norm(A, np.inf))  # 7.0

####--- with axis
"""
Matrix Example

    A = [[1, 2],
         [3, 4]]

Case 1: np.linalg.norm(A, np.inf) (no axis)

    This is the matrix ∞-norm = maximum absolute row sum.
    Row 1 sum = |1| + |2| = 3
    Row 2 sum = |3| + |4| = 7
    So, result = max(3, 7) = 7

    np.linalg.norm(A, np.inf)
    # 7.0

Case 2: axis=0 (column-wise)
    
    Each column is treated as a vector, and we compute its ∞-norm = maximum absolute value in that column.
    Column 1 = [1, 3] → max(|1|, |3|) = 3
    Column 2 = [2, 4] → max(|2|, |4|) = 4
    np.linalg.norm(A, ord=np.inf, axis=0)
    # array([3, 4])

Case 3: axis=1 (row-wise)

    Each row is treated as a vector, and we compute its ∞-norm = maximum absolute value in that row.
    Row 1 = [1, 2] → max(|1|, |2|) = 2
    Row 2 = [3, 4] → max(|3|, |4|) = 4
    np.linalg.norm(A, ord=np.inf, axis=1)
    # array([2, 4])

✅ Summary for ord = ∞
    Case	                                Meaning	Result
    np.linalg.norm(A, np.inf)	        Matrix ∞-norm (max row sum)	7.0
    np.linalg.norm(A, np.inf, axis=0)	Column ∞-norms (max abs per col)	[3, 4]
    np.linalg.norm(A, np.inf, axis=1)	Row ∞-norms (max abs per row)	[2, 4]
"""
# import numpy as np
#
# A = np.array([[1, 2],
#               [3, 4]])
#
# print(np.linalg.norm(A, np.inf))  # 7.0
# print(np.linalg.norm(A, np.inf,axis=0))
# print(np.linalg.norm(A, np.inf,axis=1))

########################--- keepdims

# A = np.array([[1, 2],
#               [3, 4]])
#
# # Without keepdims
# res1 = np.linalg.norm(A, ord=2, axis=1)
# print(res1.shape, res1)
# # (2,) [2.236, 5.0]
#
# # With keepdims
# res2 = np.linalg.norm(A, ord=2, axis=1, keepdims=True)
# print(res2.shape, res2)
# # (2,1) [[2.236], [5.0]]
#
# # Without keepdims
# print(np.linalg.norm(A, ord=2, axis=0))
# # (2,) → [3.162, 4.472]
#
# # With keepdims
# print(np.linalg.norm(A, ord=2, axis=0, keepdims=True))
# # (1,2) → [[3.162, 4.472]]


##################----- Solving Systems of Equations -----##################

# A = np.array([[2, 1], [1, 3]])
# b = np.array([8, 13])
"""
2x+y=8
x+3y=13
x=2.2
y=3.6
"""
# x = np.linalg.solve(A, b)
# print(x)  # Solves Ax = b

