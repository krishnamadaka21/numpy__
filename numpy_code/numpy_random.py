import numpy as np
"""
1.random numbers
2.random choice
3.random shuffle and permutation
4.random seed
"""

###########----- random numbers -----###########
###--- random.rand
"""
Returns random floats in the half-open interval [0.0, 1.0).
Uniform distribution.
"""

# print(np.random.rand(3))
# print(np.random.rand(2,3))

###--- random.randn

"""
Values are sampled from the standard normal distribution (also called a Gaussian distribution):
    Mean (μ) = 0
    Standard deviation (σ) = 1
📈 What is Standard Normal Distribution?
    It's a bell-shaped curve centered at 0.
    Most values are between -3 and +3.
About:
    68% of values lie between -1 and +1
    95% of values lie between -2 and +2
    99.7% lie between -3 and +3

for smaller data you will not get mean=0 and std=1
"""
# res=np.random.randn(3)
# print(np.mean(res))
# print(np.std(res))
# res=np.random.randn(10000)
# print(res)
# print(np.mean(res))
# print(np.std(res))
# res=np.random.randn(10000000)
# print(np.mean(res))
# print(np.std(res))
# res=np.random.randn(2,3)
# print(res)
# print(np.mean(res))
# print(np.std(res))
# res=np.random.randn(5,9,7)
# print(np.mean(res))
# print(np.std(res))
# res=np.random.randn(8,5,9,7)
# print(np.mean(res))
# print(np.std(res))

####--- random.randint
"""
np.random.randint(low, high=None, size=None)
Returns random integers from low (inclusive) to high (exclusive).
"""
# print(np.random.randint(1,10))
# print(np.random.randint(1,10,size=5))
# print(np.random.randint(1,10,size=11))
# print(np.random.randint(1,10,size=(2,3)))

###--- random.uniform
"""
np.random.uniform(low, high, size)
Uniform distribution between low and high.
"""
# print(np.random.uniform(1, 5))
# print(np.random.uniform(1, 5, size=4))
# print(np.random.uniform(1, 5, size=7))
# print(np.random.uniform(1, 5, size=(4,3)))

###--- random.normal
"""
loc means 'mean'
scale means 'std_dev'
use large data for precision
"""
# a=np.random.normal(loc=10, scale=2, size=4)
# print(np.mean(a))
# print(np.std(a))

# a=np.random.normal(loc=10, scale=2, size=40000)
# print(np.mean(a))
# print(np.std(a))

# a=np.random.normal(loc=10, scale=2, size=(4,2))
# print(a)
# print(np.mean(a))
# print(np.std(a))

# a=np.random.normal(loc=[5,1], scale=2, size=(4,2))
# print(a)
# print(a[:,0])
# print((a[0][0]+a[1][0]+a[2][0]+a[3][0])/4)
# print(np.mean(a[:,0]))
# # print(np.std(a))

# a=np.random.normal(loc=[[1], [5], [9], [-3]], scale=2, size=(4, 2))
# print(a)
# for i in range(4):
#     print(f"-----{i}--------")
#     print((a[i][0]+a[i][1])/2)
#     print(np.mean(a[i]))
# print(np.std(a))\
"""
If loc matches columns → each column gets its own mean.
If loc matches rows → each row gets its own mean.
If loc is scalar → same mean everywhere.
If loc is full matrix → each element has its own mean.
"""
###########----- random choice -----###########
"""
np.random.choice(array, size=None, replace=True, p=None)
p->probability
Randomly pick elements from an array.
"""
# arr = [10, 20, 30, 40]
# print(np.random.choice(arr))
# print(np.random.choice(arr,size=2))
# print(np.random.choice(arr,size=5))
# print(np.random.choice(arr,size=4,replace=False))
# print(np.random.choice(arr,size=5,replace=False))
# print(np.random.sample(arr,3))
# import random
# print(random.sample(arr,3))
# print(np.random.choice([10, 20, 30], size=5, replace=True, p=[0.2, 0.5, 0.3]))
# → random picks with probabilities
"""
What happens

    p=[0.2, 0.5, 0.3] means:
        10 has a 20% chance of being picked
        20 has a 50% chance
        30 has a 30% chance
    But this is probability per draw, not a guarantee for the final counts.
    
    So in just 5 samples, results can vary a lot. Example runs:
        [20, 20, 30, 10, 20]   → 3×20, 1×30, 1×10
        [10, 20, 20, 20, 20]   → 4×20, 1×10
        [30, 30, 20, 20, 10]   → mixed
"""
# print(np.random.choice(8,3))
# print(np.random.choice(8,3,replace=False))
"""
How it works
    np.random.choice(a, size) picks random samples from numbers 0, 1, 2, …, a-1 if a is an integer.
Here:
    a = 8 → available choices = [0,1,2,3,4,5,6,7]
    size = 3 → pick 3 elements
"""

###########----- random shuffle and permutation -----###########

"""
np.random.shuffle(arr)
Shuffles the array in-place.
"""
# a = np.array([5, 2, 3, 4])
# np.random.shuffle(a)
# print(a)

"""
np.random.permutation(arr)
returns a new array that is a random permutation (shuffled version) of array arr.
"""
# b = np.random.permutation(a)
# print(b)



###########----- random seed -----###########

# np.random.seed(42)          #this makes the output unique how many times you run below one or a code based on random
# print(np.random.randint(10))      #try to run this code no.of times with above line and without above line and observe the output
#
# np.random.seed(42)
# print(np.random.randint(10))
#
#
# np.random.seed(0)
# print(np.random.randint(10))
#
#
# np.random.seed(1)
# print(np.random.randint(10))
#
#
# np.random.seed(2)
# print(np.random.randint(10))




# rng = np.random.default_rng()
#
# # Uniform [0,1)
# rng.random(3)
# # → e.g. [0.128, 0.943, 0.554]
#
# # Random integers
# rng.integers(0, 10, size=5)
# # → e.g. [3, 7, 1, 9, 4]
#
# # Normal distribution
# rng.normal(loc=0, scale=1, size=(2,3))
# # → 2×3 matrix from N(0,1)
#
# # Shuffle
# x = np.arange(5)
# rng.shuffle(x)
# # → random permutation of [0,1,2,3,4]
#
# # Choice
# print(rng.choice([10, 20, 30], size=5, replace=True, p=[0.2, 0.5, 0.3]))
# # → random picks with probabilities

###########----- advanced -----###########
# X = np.array([
#     np.random.normal(loc=2, scale=0.5, size=2),
#     np.random.normal(loc=10, scale=0.5, size=2),
#     np.random.normal(loc=20, scale=0.5, size=2)
# ])
# print(X)
# X = np.array([
#     np.random.normal([2, 2], 0.5, size=(50, 2)),
#     np.random.normal([7, 7], 0.5, size=(50, 2)),
#     np.random.normal([2, 7], 0.5, size=(50, 2))
# ])
# print(X)


