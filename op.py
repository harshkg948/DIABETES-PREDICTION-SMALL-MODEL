import pandas as pd
import numpy as np
df = pd.read_csv('diabete.csv')
from sklearn.linear_model import LogisticRegression
X = df[['Pregnancies','Glucose','BloodPressure','SkinThickness','Insulin','BMI','DiabetesPedigreeFunction','Age']]
y = df['Outcome']
lr = LogisticRegression()
lr.fit(X,y)
a = float(input("Enter your total pregnancies: "))
b = float(input("Enter your blood glucose level: "))
c = float(input("Enter your blood pressure: "))
d = float(input("Enter your Skin Thickness: "))
e = float(input("Enter your Insulin point: "))
f = float(input("Enter your BMI: "))
g = float(input("Enter your Diabeties Prediction Function: "))
h = float(input("Enter your age: "))
predict = lr.predict([[a,b,c,d,e,f,g,h]])[0]
print(f"Pregnancies: {a}")
print(f"Glucose: {b}")
print(f"BloodPressure: {c}")
print(f"SkinThickness: {d}")
print(f"Insulin: {e}")
print(f"BMI: {f}")
print(f"DiabetesPedigreeFunction: {g}")
print(f"Age: {h}")
if predict == 0:
    print("By analysing your report you dont't have diabetes")
else:
    print("By analysing your report you have diabetes") 