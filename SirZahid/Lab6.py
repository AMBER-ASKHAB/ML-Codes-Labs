import pandas as pd
# numpy is use for numerical data but in machine learning its not madatory that all
#the features are numrric where numpy fails , in data analysis we use the pandas to read bulk of data
#SERIES = one dimentional array
#DATA FRAMES = 2D array

#=============== SERIES ========
series_pandas=pd.Series([1,2,3,4,4.5])
print("Series=\n",series_pandas)
print("Element at 0 = ",series_pandas)

dataframe_pandas=pd.DataFrame({
    "Ali":[15,7,20],
    "Ahmad":[3,5,20],
    "Bilal":[10,44,18]
})
print("DataFrame=\n",dataframe_pandas)

student_frame=pd.DataFrame({
    "Name":["Ali","Ahmad","Bilal"],
    "Gender":["Male","Male","Male",],
    "Age":[21,22,23]
})
print("Student DataFrame=\n",student_frame)

print("==== accessing specific column ===========")
print("Value of column (Name): \n",student_frame["Name"])
print("Data type  of column (Name): ",type(student_frame["Name"]))
print("\nValue of column (Name,Gender): \n",student_frame[["Name","Gender"]])
print("Data type of column (Name,Gender): ",type(student_frame[["Name","Gender"]]))

print("\n\n==== accessing specific Values ===========\n")
print("Value by indexes, element at (0,2)",student_frame.iloc[1:3,0:2])
print("value by the name of column , using loc , value of name  ",student_frame.loc[0,"Name"])
print("slicing\n",student_frame.loc[1:3,["Name","Gender"]])
print("slicing\n",student_frame.loc[1:3,"Name":"Age"])
#== print mask

print("========== MASK PRINTING =========== ")
print("mask: \n", student_frame["Age"]>22)

print("============ GIVING NAMES TO ROWS =========== ")
student_frame.index=["Row1","Row2","Row3"]
print("marks after numbers\n",student_frame)

#======== aggregate functions ,


