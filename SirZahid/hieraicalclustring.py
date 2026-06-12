import matplotlib.pyplot as plt
import pandas as pd
from sklearn.datasets import load_iris
from scipy.cluster.hierarchy import dendrogram ,linkage
from sklearn.cluster import AgglomerativeClustering
iris=load_iris()
x=iris.data
x=x[:,2:4]
model=AgglomerativeClustering(
    n_clusters=3,
    linkage='single'
)
labels=model.fit_predict(x)
plt.scatter(x[:,0],x[:,1],c=labels,cmap="tab10")
plt.show()
z=linkage(x,method="single")
plt.figure(figsize=(20,5))
dendrogram(z)
plt.title("degrogram iris dataset")
plt.xlabel("data points")
plt.ylabel("distance")
plt.show()