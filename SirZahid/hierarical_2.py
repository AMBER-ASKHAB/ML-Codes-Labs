import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from scipy.cluster.hierarchy import dendrogram, linkage, fcluster
from sklearn.cluster import AgglomerativeClustering

# Load data
iris = load_iris()
x = iris.data[:, 2:4]

# Hierarchical linkage
z = linkage(x, method='single')

# Plot dendrogram
plt.figure(figsize=(20,5))
dendrogram(z)
plt.title("Dendrogram - Iris Dataset")
plt.xlabel("Data Points")
plt.ylabel("Distance")
plt.axhline(y=1.5, color='r', linestyle='--')
plt.show()

# Choose clusters based on cut height
clusters = fcluster(z, t=1.5, criterion='distance')
print(clusters)
# Number of clusters
n_clusters = len(set(clusters))
print("Number of clusters:", n_clusters)

# Apply AgglomerativeClustering
model = AgglomerativeClustering(
    n_clusters=n_clusters,
    linkage='single'
)

labels = model.fit_predict(x)

# Scatter plot
plt.scatter(x[:,0], x[:,1], c=labels, cmap='tab10')
plt.xlabel("Petal Length")
plt.ylabel("Petal Width")
plt.title("Agglomerative Clustering")
plt.show()