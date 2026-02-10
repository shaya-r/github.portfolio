import pandas as pd
from sklearn.model_selection import train_test_split
import numpy as np


df = pd.read_excel('/Users/shayaraziorrouh/Desktop/Machine Learning/Code for Mashine Learning/boston_housing_extended_dataset.xlsx')

X, y = df.iloc[:, :-1].values, df.iloc[:, -1].values
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0)

from sklearn.linear_model import Lasso

lasso = Lasso().fit(X_train, y_train)
print("lasso training set score: {:.2f}".format(lasso.score(X_train, y_train)))
print("lasso test scores: {:.2f}".format(lasso.score(X_test, y_test)))
print("lasso number of features used:", np.sum(lasso.coef_!=0))
#not enough features left!!! so not good (4)

lasso001 = Lasso(alpha = 0.01, max_iter = 100000).fit(X_train, y_train)
print("lasso001 training set score: {:.2f}".format(lasso001.score(X_train, y_train)))
print("lasso001 test scores: {:.2f}".format(lasso001.score(X_test, y_test)))
print("lasso001 number of features used:", np.sum(lasso001.coef_!=0))
#this would be the best option but not good tbh

lasso00001 = Lasso(alpha = 0.0001, max_iter = 100000).fit(X_train, y_train)
print("lasso00001 training set score: {:.2f}".format(lasso00001.score(X_train, y_train)))
print("lasso00001 test scores: {:.2f}".format(lasso00001.score(X_test, y_test)))
print("lasso00001 number of features used:", np.sum(lasso00001.coef_!=0))