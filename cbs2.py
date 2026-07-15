import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn import tree
import matplotlib.pyplot as plt




data = pd.read_excel("file.xlsx")
print("First Five Rows")
print(data.head())
print("\nDataset Shape")
print(data.shape)
print("\nColumn Names")
print(data.columns.tolist())

X = data[[
   "sepal length (cm)",
   "sepal width (cm)",
   "petal length (cm)",
   "petal width (cm)"
]]
y = data["species_name"]


X_train, X_test, y_train, y_test = train_test_split(
   X,
   y,
   test_size=0.20,
   random_state=42
)


model = DecisionTreeClassifier(
   criterion="gini",
   max_depth=4,
   random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)


accuracy = accuracy_score(y_test, predictions)
print("\nAccuracy =", accuracy)
print("\nClassification Report")
print(classification_report(y_test, predictions))
print("\nConfusion Matrix")
print(confusion_matrix(y_test, predictions))


plt.figure(figsize=(14,8))
tree.plot_tree(
   model,
   feature_names=X.columns,
   class_names=model.classes_.astype(str),
   filled=True,
   rounded=True,
   fontsize=10
)
plt.title("Decision Tree")
plt.show()


new_data = pd.DataFrame({
   "sepal length (cm)": [5.0],
   "sepal width (cm)": [3.4],
   "petal length (cm)": [1.5],
   "petal width (cm)": [0.2]
})
prediction = model.predict(new_data)
print("\nPrediction for New Data =", prediction[0])
