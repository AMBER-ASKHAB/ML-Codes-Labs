import numpy as np
import pandas as pd
class categorical_NB:
    def computePriorProb(self,y):
        prior={}
        countD={}
        total=len(y)
        classes=np.unique(y)
        for c in classes:
            count=np.sum(y==c)
            countD[c] = count
            prior[c]=count/total
        return prior,countD

    def computeliklihood(self,X,Y,countyN):
            print(X)
            problik={}
            col=X.columns
            print(col)
           # Y = np.array(Y)
            classes = np.unique(Y)
            for c in classes:
                data = X[Y == c]
                print(data)
                for col_name in X.columns:
                    unique_vals = X[col_name].unique()
                    for val in unique_vals:
                        count = np.sum(data[col_name] == val)
                        problik[(col_name, val, c)] = (count / countyN[c])
            print(problik)
            return problik
    def fit(self,x,y):
        y=np.array(y)
        p, countyN = self.computePriorProb(Y)
        print("PROBABILITY OF YES/NO = ",p)
        lik=self.computeliklihood(X, Y, countyN)
        return p,lik

    def likProduct(self,test,status,likelihood):
        col = ["Outlook ", "Temp ", "Humidity ", "Wind "]
        product = 1
        for i,j in zip(test,col):
            product*=likelihood[(j,i,status)]
        return product

    def predict(self,test,prior,likelihood):
        testRow=np.array(test)
        pYes=prior["Yes"]* (self.likProduct(test,"Yes",likelihood))
        pNo= prior["No"] * (self.likProduct(test,"No",likelihood))
        if(pYes>pNo):
            print("OUTPUT IS YES")
        else:
            print("OUTPUT IS NO")
        return

df=pd.read_csv("Playing Tennis Dataset (1).csv")
#print(df.columns)
Y=df["PlayTennis "]
Y = Y.str.strip()
X=df.drop("PlayTennis ",axis=1)

cd=categorical_NB()
prior,likelihood=cd.fit(X,Y)
print(prior)
print(likelihood)

cd.predict(["Overcast " ,"Hot ","High " ,"Weak "],prior,likelihood)


'''
import numpy as np
import pandas as pd

class CategoricalNB:
    def __init__(self, laplace=1):
        self.laplace = laplace  # smoothing parameter
        self.prior = {}
        self.likelihood = {}
        self.classes = None
        self.features = None

    # 1️⃣ Compute prior probabilities P(C)
    def computePriorProb(self, y):
        total = len(y)
        self.classes = np.unique(y)
        self.prior = {c: np.sum(y == c) / total for c in self.classes}

    # 2️⃣ Compute likelihoods P(x_i | C) with Laplace smoothing
    def computeLikelihood(self, X, Y):
        self.features = X.columns.tolist()
        self.likelihood = {}

        for c in self.classes:
            data = X[Y == c]
            for col in self.features:
                unique_vals = X[col].unique()
                for val in unique_vals:
                    count = np.sum(data[col] == val)
                    # Laplace smoothing
                    self.likelihood[(col, val, c)] = (count + self.laplace) / \
                                                     (len(data) + self.laplace * len(unique_vals))

    # 3️⃣ Fit the model
    def fit(self, X, Y):
        # Clean data: strip spaces and lowercase
        X = X.applymap(lambda x: x.strip().capitalize() if isinstance(x, str) else x)
        Y = Y.str.strip().capitalize()

        self.computePriorProb(Y)
        self.computeLikelihood(X, Y)
        print("Prior probabilities:", self.prior)
        print("Likelihood dictionary keys sample:", list(self.likelihood.keys())[:10])

    # 4️⃣ Compute product of likelihoods for a test row
    def likelihoodProduct(self, test_row, cls):
        product = 1
        for feature, value in zip(self.features, test_row):
            key = (feature, value.capitalize(), cls)
            product *= self.likelihood.get(key, 1e-6)  # small value if unseen
        return product

    # 5️⃣ Predict class for single or multiple rows
    def predict(self, X_test):
        # Clean test data
        X_test = [x.capitalize() if isinstance(x, str) else x for x in X_test]

        results = {}
        for cls in self.classes:
            results[cls] = self.prior[cls] * self.likelihoodProduct(X_test, cls)

        # Return class with highest posterior probability
        predicted_class = max(results, key=results.get)
        return predicted_class

# ================================
# Example usage on your Tennis dataset
# ================================

df = pd.read_csv("../Playing Tennis Dataset (1).csv")

# Separate features and target
Y = df["PlayTennis "]
X = df.drop("PlayTennis ", axis=1)

# Initialize and train the model
nb = CategoricalNB(laplace=1)
nb.fit(X, Y)

# Predict a new sample
sample = ["Sunny", "Hot", "High", "Weak"]
prediction = nb.predict(sample)
print("Prediction for sample", sample, "is:", prediction)
'''



