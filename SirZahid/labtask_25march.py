import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import PolynomialFeatures

np.random.seed(10)
from sklearn.linear_model import LinearRegression
x=np.random.uniform(-100,100,50).reshape(-1,1)
print("values of x ",x)
#polynomial generation
y=8*x**2+3*x+5 + np.random.normal(0,100,50).reshape(-1,1)
poly_f=PolynomialFeatures(degree=2)

x_poly=poly_f.fit_transform(x)

print("x before applying",x)
print("x after applying",x_poly)

lr_poly=LinearRegression()
lr_poly.fit(x_poly,y)
value=[[-95.84961013]]
value_poly=poly_f.transform(value)
y_P_poly=lr_poly.predict(value_poly)
print("pridected value = ",y_P_poly)