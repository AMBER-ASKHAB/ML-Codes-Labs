import  numpy as np
arr=np.array([[2.5, 3.7, 3.8],[2.4,2.9,3.7],[3.98,2.1,2.7]])
print("Dimensions of  arr :", arr[0][1])
print("Boolean mask = ", arr>3.5)#boolean mask

filteredArray=arr[arr>3.5]
print("Filtered array (arr>3.5) = ",filteredArray)
filteredArray=arr[(arr>=2.5) & (arr<=3.5)]
print(filteredArray)

a2=np.arange(50)
print("Arrange funciton = ",a2)

a3=np.arange(5,45)
print("Arrange with stop condition ",a3)

a3=np.arange(5,45,2)
print("Arrange with stop condition and step ",a3)


a5=a2.reshape(5,10)
print(a5)
#will pick 2nd dimension according to first one
a6=a2.reshape(-2,5)
print(a6)
a7=a2.reshape(5,5,2)
print(a7)
a8=a5.flatten()
print("Flat array ", a8)
a9=np.zeros(30)
print(a9)
a10=np.ones(30)
print(a10)

#===== numpy functions arithmetic
print("min: ", arr.min())
print("max: ", arr.max())
print("mean: ", arr.mean())
print("stand Deviation : ", arr.std())
#===== via numpy
print(np.mean(arr))

#==== axis in array
a3=a2.reshape(5,10)
print("axis= ",a3)
print("min row wise axis 1 : ", arr.min(axis=0))
print("min row wise axis 1 : ", arr.min(axis=1))

#======== variance
print("mean: ", arr.var())
print("array= ",arr)
a22=np.sqrt(arr)
print("square root of arr = ",a22)
#===== accessing an element of array
print(arr[1][1])
print(arr[1,1])

lst=[]
for i in range (2):
    for j in range (1,3):
        lst.append([i,j])
lstn=np.array(lst)
print(lst)
print(lstn.reshape(2,4))
print(arr[0:2, 1:3])
print(arr[0:2][1:2])
