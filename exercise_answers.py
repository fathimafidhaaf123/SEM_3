# ============================================================
# STEP 1 : IMPORT LIBRARIES
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt

# Splitting data
from sklearn.model_selection import train_test_split

# Decision Tree
from sklearn.tree import DecisionTreeClassifier
from sklearn import tree

# Random Forest
from sklearn.ensemble import RandomForestClassifier

# Evaluation
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# ============================================================
# STEP 2 : LOAD DATASET
# ============================================================

data = pd.read_excel("file.xlsx")

# ============================================================
# STEP 3 : UNDERSTAND DATA
# ============================================================

print("First Five Rows")
print(data.head())

print("\nShape of Dataset")
print(data.shape)

print("\nColumn Names")
print(data.columns)

print("\nDataset Information")
print(data.info())

print("\nMissing Values")
print(data.isnull().sum())

# ============================================================
# STEP 4 : SELECT FEATURES (X) AND TARGET (y)
# ============================================================

X = data[
    [
        "sepal length (cm)",
        "sepal width (cm)",
        "petal length (cm)",
        "petal width (cm)"
    ]
]

y = data["species_name"]

# ============================================================
# STEP 5 : SPLIT DATA
# ============================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# ============================================================
# STEP 6 : CREATE DECISION TREE MODEL
# ============================================================

dt_model = DecisionTreeClassifier(
    criterion="gini",
    max_depth=4,
    random_state=42
)

# ============================================================
# STEP 7 : TRAIN MODEL
# ============================================================

dt_model.fit(X_train, y_train)

# ============================================================
# STEP 8 : PREDICT
# ============================================================

dt_prediction = dt_model.predict(X_test)

# ============================================================
# STEP 9 : EVALUATE MODEL
# ============================================================

print("\n============== DECISION TREE ==============")

print("\nAccuracy")

print(accuracy_score(y_test, dt_prediction))

print("\nClassification Report")

print(classification_report(y_test, dt_prediction))

print("\nConfusion Matrix")

print(confusion_matrix(y_test, dt_prediction))

# ============================================================
# STEP 10 : DRAW TREE
# ============================================================

plt.figure(figsize=(14,8))

tree.plot_tree(
    dt_model,
    feature_names=X.columns,
    class_names=dt_model.classes_,
    filled=True,
    rounded=True,
    fontsize=10
)

plt.title("Decision Tree")

plt.show()

# ============================================================
# STEP 11 : RANDOM FOREST
# ============================================================

rf_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# ============================================================
# STEP 12 : TRAIN RANDOM FOREST
# ============================================================

rf_model.fit(X_train, y_train)

# ============================================================
# STEP 13 : RANDOM FOREST PREDICTION
# ============================================================

rf_prediction = rf_model.predict(X_test)

# ============================================================
# STEP 14 : RANDOM FOREST EVALUATION
# ============================================================

print("\n============== RANDOM FOREST ==============")

print("\nAccuracy")

print(accuracy_score(y_test, rf_prediction))

print("\nClassification Report")

print(classification_report(y_test, rf_prediction))

print("\nConfusion Matrix")

print(confusion_matrix(y_test, rf_prediction))

# ============================================================
# STEP 15 : PREDICT NEW FLOWER
# ============================================================

new_flower = pd.DataFrame({

    "sepal length (cm)": [5.0],
    "sepal width (cm)": [3.4],
    "petal length (cm)": [1.5],
    "petal width (cm)": [0.2]

})

dt_result = dt_model.predict(new_flower)

rf_result = rf_model.predict(new_flower)

print("\nDecision Tree Prediction")

print(dt_result[0])

print("\nRandom Forest Prediction")

print(rf_result[0])