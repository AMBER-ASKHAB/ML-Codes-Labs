import numpy as np
list=[1]
#creating array of numpy
arr=np.array([1,2,3,4,5])
print("type of arr :", type(arr))
arr=np.array([1,"ali"])
print("Datatype  of values in  arr :", arr.dtype)
arr=np.array([1,True,4])
print("Datatype  of values in  arr :", arr.dtype)
arr=np.array([1,2.5,4])
print("Datatype  of values in  arr :", arr.dtype)
# it chooses data type which can take all the values
# one datatype that can store all the values
#---- we can change the size of it also
arr_float32=np.array([1,2.5,4],dtype=np.float32)
print("Datatype  of values in  arr :", arr_float32.dtype)
#it also type cast
arr_float32=np.array(["1","2.5","4"],dtype=np.str_)
print("Datatype  of values in  arr :", arr_float32.dtype)
#= no of elements (shape)
print("shape of  arr :", arr.shape)
#= dimensions
print("dimension = ",arr.ndim)
print("last element is  = ",arr_float32[-1])
arr_float32=np.array([9,2.5,4],dtype=np.float32)
print("element after multiplying 2 ",arr_float32*2)
print("element after multiplying with self ",arr_float32*arr_float32)
print("element > 2 ",arr_float32>2)
arr_float=np.array([[9,2,4],[1,2,2]])
print(arr_float)