import numpy as np


class KNN:
    def __init__(self,k=3):
        self.k=k
        self.train_X=None
        self.train_y=None

    def fit(self,trainX,trainY):
        self.train_X=np.asarray(trainX,dtype=np.float64)
        self.train_y=np.array( trainY)

    def predict(self,newRec):
        newRec=np.asarray(newRec,dtype=np.float64)
        diff=self.train_X-newRec
        square=diff**2
        sumValue=np.sum(square,axis=1)
        distance=np.sqrt(sumValue)
        nearest_indexes=np.argsort(distance)[:self.k]
        print(nearest_indexes)
        #it will sort the indexes [78,72,71,75]=[2,1,3,0]
        labels=self.train_y[nearest_indexes]
        print(labels)
        unique,count=np.unique(labels,return_counts=True)
        return unique[np.argmax(count)]


x=[[3.9,40],[3.8,44],[3.9,88]]
y = ["yes","no",'yes']
p=[3.7,30]
obj=KNN()
obj.fit(x,y)
val=obj.predict(p)
print(val)
