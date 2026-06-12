import numpy
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def confusion_calculation(y,y_hat,positive):
    tp = 0
    fp = 0
    fn = 0
    tn = 0

    for i in range(len(y)):
        if y[i] == y_hat[i]:
            if y[i] == positive and y_hat[i] == positive:
                tp = tp + 1
            else:
                tn = tn + 1
        else:
            if y[i] == positive and y_hat[i] != positive:
                fn = fn + 1
            else:
                fp = fp + 1

    print(tp, "--", fp, "--", fn, "--", tn)
    matrix = np.asarray(([tp, fn], [fp, tn]))
    print(matrix)
    return matrix

def showGraph(matrix):
    sns.heatmap(matrix, annot=True, cmap="Blues", xticklabels=["dog", "cat"],
                yticklabels=["dog", "cat"])
    plt.show()

def calculateDistance(matrix):
    x = matrix
    p1 = [1, 2]
    diff = x - p1
    sqOfDiff = diff ** 2
    addSqOfDiff = numpy.sum(sqOfDiff, axis=1)
    result = np.sqrt(addSqOfDiff)
    print(result)


y =     ["dog", "cat", "dog", "cat", "dog", "cat", ]
y_hat = ["dog", "dog", "cat", "cat", "cat", "cat"]
positive = "dog"
matrix=confusion_calculation(y,y_hat,positive)
#showGraph(matrix)
calculateDistance(matrix)