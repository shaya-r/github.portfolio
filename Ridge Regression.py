import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.linear_model import Ridge


df = pd.read_excel('/Users/shayaraziorrouh/Desktop/Machine Learning/Code for Mashine Learning/boston_housing_extended_dataset.xlsx')

X, y = df.iloc[:, :-1].values, df.iloc[:, -1].values
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0)
lr = LinearRegression().fit(X_train, y_train) #because I am comparing it to the ridge regression


print("lr training set score: {:.2f}".format(lr.score(X_train, y_train)))
print("lr test set score: {:.2f}".format(lr.score(X_test, y_test)))

ridge = Ridge().fit(X_train, y_train)
print("ridge training set score: {:.2f}".format(ridge.score(X_train, y_train)))
print("ridge test scores: {:.2f}".format(ridge.score(X_test, y_test)))

ridge10 = Ridge(alpha = 10).fit(X_train, y_train)
print("ridge10 training set score: {:.2f}".format(ridge10.score(X_train, y_train)))
print("ridge10 test set score: {:.2f}".format(ridge10.score(X_test, y_test)))

ridge01 = Ridge(alpha = 1).fit(X_train, y_train)
print("ridge01 training set score: {:.2f}".format(ridge01.score(X_train, y_train)))
print("ridge01 test set score: {:.2f}".format(ridge01.score(X_test, y_test)))

ridge001 = Ridge(alpha = 0.1).fit(X_train, y_train)
print("ridge001 training set score: {:.2f}".format(ridge001.score(X_train, y_train)))
print("ridge001 test set score: {:.2f}".format(ridge001.score(X_test, y_test)))

