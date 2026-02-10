import pandas as pd
diabetes = pd.read_csv("/Users/shayaraziorrouh/Desktop/Machine Learning/Code for Mashine Learning/diabetes.csv")

print(diabetes.head())

features_set = ['pregnant', 'insulin','bmi','age', 'glucose', 'bp', 'pedigree']
features = diabetes[features_set]
target = diabetes.label

from sklearn.model_selection import train_test_split
features_train , features_test, target_train, target_test = \
train_test_split(features, target, test_size= 0.3)

from sklearn.naive_bayes import GaussianNB
model = GaussianNB()

model.fit(features_train, target_train)
predictions = model.predict(features_test)

train_accuracy = model.score(features_train, target_train)
print("Accuracy on training set : {:3f}".format(train_accuracy))
test_accuracy = model.score(features_test, target_test)
print("Accuracy on test set : {:3f}".format(test_accuracy))


# plot 1
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt

cm = confusion_matrix(target_test, predictions)
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=model.classes_)

plt.figure(figsize=(6,4))
disp.plot(cmap='Blues')
plt.title("Confusion Matrix")
plt.show()

# Plot 2
from sklearn.metrics import roc_curve, auc

probs = model.predict_proba(features_test)[:, 1]   # probability for class 1
fpr, tpr, thresholds = roc_curve(target_test, probs)
roc_auc = auc(fpr, tpr)

plt.figure(figsize=(6,4))
plt.plot(fpr, tpr, label=f"AUC = {roc_auc:.3f}")
plt.plot([0,1], [0,1], linestyle='--')
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("ROC Curve")
plt.legend()
plt.show()

# Plot 3
from sklearn.metrics import precision_recall_curve, average_precision_score

precision, recall, thresholds = precision_recall_curve(target_test, probs)
avg_precision = average_precision_score(target_test, probs)

plt.figure(figsize=(6,4))
plt.plot(recall, precision, label=f"AP = {avg_precision:.3f}")
plt.xlabel("Recall")
plt.ylabel("Precision")
plt.title("Precision–Recall Curve")
plt.legend()
plt.show()