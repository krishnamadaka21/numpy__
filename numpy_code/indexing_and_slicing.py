import numpy as np
#######################----- 1D, 2D, and multi-dimensional indexing -----#######################
# a=np.array([1,2,3,4,5])
# print(a[1])
# print(a[1:2])
# print(a[1:3])
# print(a[[1]])
# print(a[[1,3]])
b = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9],
              [3, 2, 1]])
# print(b[1])
# print(b[0:2])
# print(b[:,1])
# print(b[:,1:2])
# print(b[[1]])
# print(b[[1,3]])
# print(b[[1,3],:])
# print(b[[1,3],[0,2]])
# c=np.array([[[1,2,3],
#              [2,3,1],
#              [3,1,2]],
#             [[4,5,6],
#              [5,6,4],
#              [6,4,5]]])
# print(c)
# print(c[1,0,1])
# print(c[1,0,:])
# print(c[0,:,0])
# print(c[0])
# print(c[0,:,:])



#######################----- boolean indexing -----#######################

##-boolean indexing
# a = np.array([10, 20, 30, 40, 50])
# mask = a > 30
# print(mask)          # [False False False  True  True]
# print(a[mask])       # [40 50]
# # OR directly:
# print(a[a > 30])     # [40 50]
# a=np.array([[1,2,3],
#             [4,5,6],
#             [7,8,9]])
# mask=a%2==1
# print(mask) #shape same as 'a'
# print(a[mask])  #shape always 1D

##-combining condition
# a = np.array([11, 22, 30, 42, 50])
# print(a[(a > 20) & (a < 50)])  # [30 40]
# print(a[(a%2==0) | (a%3==0)])
# most possible errors
# print(a[a%2==0 | a%3==0])  #parenthesis mandatory
# print(a[(a%2==0) or (a%3==0)]) #for series logical operations will not work only use bitwise

##--modification using boolean

# a = np.array([11, 22, 13, 42, 47])
# a[a%2==1] = 0
# print(a)   # [ 0  0 30 40 50]
# a=np.array([[1,2,3],
#             [4,5,6],
#             [7,8,9]])
# mask=a%2==1
# a[mask]=0
# print(a)

##--np.where()

# a= np.array([11, 22, 13, 42, 17])
# mask=a<18
# print(mask)
# indices=np.where(a<18) #return indices
# print(indices)
# a[indices]=20
# print(a)
# print(np.where(a<18,0,18))
# print(np.where(a<18,'not eligible','eligible'))



#######################----- fancy indexing -----#######################
# a=np.array([1,2,3,4,5,6])
# print(a[[0,3,5]])

# b = np.array([[11, 12],
#               [21, 22],
#               [31, 32],
#               [41, 42]])
#
# rows = [0, 2]
# print(b[[0,2]])
# # [[11 12]
# #  [31 32]]

# a = np.array([[10, 20, 30],
#               [40, 50, 60],
#               [70, 80, 90]])
#
# row_indices = [0, 1, 2]
# col_indices = [2, 1, 0]
# print(a[row_indices])
# print(a[row_indices, col_indices])  # [30 50 70]
# print(a[:,[0,2]])
# print(a[[0,2],:])

#######################----- - Slicing and subsetting arrays -----#######################
"""
✅ What Is Slicing?
    Slicing is a way to extract a part (subset) of an array using the : syntax:
syntax:array[start:stop:step]
    start: index to begin (inclusive)
    stop: index to end (exclusive)
    step: how many elements to skip
"""
# ##1D Slicing (Vector)
# a = np.array([10, 20, 30, 40, 50])
#
# print(a[1:4])     # [20 30 40]
# print(a[:3])      # [10 20 30]
# print(a[::2])     # [10 30 50]
# print(a[::-1])    # [50 40 30 20 10] → reversed
#
# ##2D Slicing (Matrix)
#
# b = np.array([[ 1,  2,  3],
#               [ 4,  5,  6],
#               [ 7,  8,  9]])
#
# print(b[0:2, 1:])
# # [[2 3]
# #  [5 6]]
#
# print(b[:, 0])      # [1 4 7] → first column
# print(b[1])         # [4 5 6] → second row

"""
✅ What Is Subsetting?
    Subsetting means extracting specific parts using:
            Slices (:)
            Boolean conditions
            Fancy indexing
"""
# b = np.array([[ 1,  2,  3],
#               [ 4,  5,  6],
#               [ 7,  8,  9]])
# #Subsetting with conditions (Boolean Indexing)
# print(b[b > 4])    # [5 6 7 8 9]
# #🎯 Used to filter values from an array.
#
# #Subsetting full rows or columns(fancy indexing)
# print(b[:, [0, 2]])   # Columns 0 and 2
# print(b[[0, 2], :])   # Rows 0 and 2
# #✅ Use this in feature selection or data splitting.
#
# #Subsetting in Higher Dimensions (3D)(slicing)
# c = np.arange(24).reshape(2, 3, 4)  # shape = (2 blocks, 3 rows, 4 cols)
# print(c[0, 1, :])  # Second row of first block
# print(c[:, :, 2])  # All blocks → all rows → column 2
