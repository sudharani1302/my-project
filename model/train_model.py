# pandas is a python library
# used to store and manipulate data in table format Ex. (Excel Sheet)
# as is the predefined keyword used to assign shortcut names "Ex". pd
import pandas as pd

# sklearn - Machine Learning Library
# LinearRegression - Machine Learning Algorithm (Ex. Lines X-axis & y-axis)
# Stright Lines
from sklearn.linear_model import LinearRegression

# used to save and load trained ML model
import joblib


# define data
data = {
    "size" : [500,800,1000,1500,2000],
    "bedrooms" : [1,2,2,3,4],
    "price" : [25,40,50,75,100]
}

# convert dictonary to DataFrame
df = pd.DataFrame(data)

# input features (X)
X = df[["size","bedrooms"]]

# y output feature
y = df["price"]


# create ML Model
model = LinearRegression()


# train model
model.fit(X,y)


# save the traning model
joblib.dump(model,"house_price_model.pkl")

print("Basic Model Ready for MLOps")






