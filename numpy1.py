import numpy as np

a=np.array([10,20,30,40])

print(a)
print(a[2])

x=np.array([[1,2,3,4],
           [10,20,30,40]])

print(x)
print(x.ndim)
print(x.shape)
print(x.size)
print(x.dtype)
print(f"=="*27)


print(x[0][1])
print(x[0:2,2:4])
print(f"=="*27)

arr=np.array([10,20,30,40,50,60])
l=arr.reshape([2,3])
print(l)
print(f"=="*27)

print(arr*5)
print(f"=="*27)

#==========================================================
"""joins"""

arr1=np.array([[1,2],[3,4]])
arr2=np.array([[7,8],[6,9]])

arr=np.concatenate((arr1,arr2),axis=1)
print(arr)
print(f"=="*27)
arr=np.concatenate((arr1,arr2),axis=0)
print(f"{arr}")
print(f"=="*27)

#============================================================
"""stack"""

arr=np.stack((arr1,arr2),axis=1)
print(arr)
print(f"=="*27)


arr=np.hstack((arr1,arr2))
print(f"{arr}")
print(f"=="*27)

arr=np.vstack((arr1,arr2))
print(f"{arr}")
print(f"=="*27)

arr=np.dstack((arr1,arr2))
print(f"{arr}")
print(f"=="*27)

#=======================================
"""split arrays"""

q=np.array([1,2,3,4])
p=np.array_split(q,2)
print(f"{p}")
print(f"=="*27)

#==========================================
"""split 2d array"""

arr3=np.array([[2,3],[1,4],[7,8],[2,9]])

arr0=np.array_split(arr3,2)
print(f"{arr0}")
print(f"=="*27)

#=========================================
"""sorting of arrays"""
"""it sorts the array in ascending order"""
arr = np.array([[3, 2, 4], [5, 0, 1]])

v=np.sort(arr)
print(f"{v}")
print(f"=="*27)

#===========================================
"""searching of arrays"""
"""returns the index of specofic number"""

w=np.array([5,2,5,4,5])
s=np.where(w==5)
print(s)
print(f"=="*27)

#============================================

"""data distribution"""
"""Generate a 1-D array containing 100 values, where each value has to be 3, 5, 7 or 9.

The probability for the value to be 3 is set to be 0.1

The probability for the value to be 5 is set to be 0.3

The probability for the value to be 7 is set to be 0.6

The probability for the value to be 9 is set to be 0"""

from numpy import random
x=random.choice([3,5,7,9],p=[0.1,0.3,0.6,0],size=(100))
print(x)
print(f"=="*27)

#p=probability #size= size of array 

#==============================================================================
"""shuffling of arrays"""

e=np.array([9,5,7,3,4])
random.shuffle(e)
print(e)
print(f"=="*27)


#===============================================================================

