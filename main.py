# Import Section
import time # Potential usage, tbd
import requests # Also potential, assuming we have to query PharmGKB


import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.input import SimpleImputer
from sklearn.decomposition import TruncatedSVD
from sklearn.svm import SVC
from sklearn.metric import (
        accuracy_score,
        precision_score,
        recall_score,
        classification_report,
        confusion_matrix,
    )


# Data Input / Loading / Cleaning
file path = "chemical_compounds.csv" # Change based on own file path (copy + paste)
df = pd.read_csv(file_path)

print(f"Loaded dataset: {df.shape[0]} compunds, {df.shape[1]} columns.")
print(f"Class distribution: \n{df['Class'].value_counts()}\n")

#Seperate target labels, identifiers & descriptors
compoundID = df["CID"]
y = df["Class"]


#Drop
colsToDrop = ["CID", "Class"]
if "PUBCHEM_COORDINATE_TYPE" in df.columns:
    cols_to_drop.append("PUBCHEM_COORDINATE_TYPE")

x = df.drop(columns=colsToDrop)

x = x.apply(pd.to_numeric, errors="coerce") #turn text-formatted nums into math-ready nums and anything else NaN


# Data Processing
# Split data into training and testing sets
xTrain, xTest, yTrain, yTest = train_test_split(
    x, y, test_size=0.2, random_state=42, stratify=y
)

# Handle missing values
imputer = SimpleImputer(strategy="median")
xTrain = imputer.fit_transform(xTrain)
xTest = imputer.transform(xTest)

# Standardize the data
scaler = StandardScaler()
xTrain = scaler.fit_transform(xTrain)
xTest = scaler.transform(xTest)

# Reduce dimensionality
svd = TruncatedSVD(n_components=50, random_state=42)
xTrain = svd.fit_transform(xTrain)
xTest = svd.transform(xTest)

# Display processed data information
print("Training data shape:", xTrain.shape)
print("Testing data shape:", xTest.shape)
print("Explained variance:", svd.explained_variance_ratio_.sum())

# Model Training
# Model Eval.

# Make predictions on the testing data
yPred = bestModel.predict(xTest)

# Calculate evaluation metrics
accuracy = accuracy_score(yTest, yPred)
precision = precision_score(yTest, yPred, zero_division=0)
recall = recall_score(yTest, yPred, zero_division=0)

# Display evaluation results
print("\nModel Evaluation Results:")
print(f"Accuracy: {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall: {recall:.4f}")

# Display classification report
print("\nClassification Report:")
print(classification_report(yTest, yPred, zero_division=0))

# Display confusion matrix
print("\nConfusion Matrix:")
print(confusion_matrix(yTest, yPred))
# Model Eval.


# Screening
