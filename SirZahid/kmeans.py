from sklearn.datasets import load_iris
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
iris=load_iris()
x=iris.data
x=x[:,2:4]
kmeansModel=KMeans(n_clusters=3,random_state=0)
kmeansModel.fit(x)
#to know the boundary of clusters
pred=kmeansModel.predict(x) # to which cluster every datapoint belongs to
center=kmeansModel.cluster_centers_
#plot data points
plt.scatter(x[:,0],x[:,1],c=pred,cmap="tab10")
#plot centers
plt.scatter(center[:,0],center[:,1], color="red",s=200,marker="x")
plt.show()
#we have to calculate the distance of centriod from data points
#distance value direct relation to error
#d=d1+d2+d3.....
#inertia => sum of distances from every centroid to datapoints in tis sluster
print("inertia at k = 3 ",kmeansModel.inertia_)
inertia=[]
for k in range(1,10):
    model=KMeans(n_clusters=k,random_state=0)
    model.fit(x)
    #print("Inertia of k means at k = "+str(k)+" is ",model.inertia_)
    inertia.append(model.inertia_)
plt.plot(range(1,10),inertia,marker="o")
plt.show()
#algo method to find out value of k , inertia m 3 k bad major change n a rha to 3 suitable h
