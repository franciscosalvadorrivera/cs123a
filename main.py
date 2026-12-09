# =============
#Import Section
#=============

import time # Potential usage, tbd
import requests # Also potential, assuming we have to query PharmGKB


import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.decomposition import TruncatedSVD
from sklearn.svm import SVC
from sklearn.metrics import (
        accuracy_score,
        precision_score,
        recall_score,
        classification_report,
        confusion_matrix,
    )

#==================================
# Data Input / Loading / Cleaning
#==================================

file_path = "chemical_compounds.csv" # Change based on own file path (copy + paste)
df = pd.read_csv(file_path)

print(f"Loaded dataset: {df.shape[0]} compunds, {df.shape[1]} columns.")
print(f"Class distribution: \n{df['Class'].value_counts()}\n")

#Seperate target labels, identifiers & descriptors
compoundID = df["CID"]
y = df["Class"]


#Drop
colsToDrop = ["CID", "Class"]
if "PUBCHEM_COORDINATE_TYPE" in df.columns:
    colsToDrop.append("PUBCHEM_COORDINATE_TYPE")

x = df.drop(columns=colsToDrop)

x = x.apply(pd.to_numeric, errors="coerce") #turn text-formatted nums into math-ready nums and anything else NaN

#===========================
# Data Processing
#===========================

# Split data into training and testing sets
# (Updated so it keeps track of var  compoundID as well --> ensures assignment stays)
xTrain, xTest, yTrain, yTest, cidTrain, cidTest = train_test_split(
    x, y, compoundID, test_size=0.2, random_state=42, stratify=y
)

# Handle missing values;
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

#=====================================
# Model Training
#=====================================

svc = SVC(probability=True, random_state=42)
#maps hyperparameter names to list of values (used later for BRAF-V600E molecules)
paramGrid = {
        "C": [0.1, 1, 10, 100],
        "kernel": ["linear" , "rbf"],
        "gamma": ["scale", "auto"],
        }

gridSearch = GridSearchCV(
        estimator = svc,
        param_grid = paramGrid,
        cv = 5, #should split xTrain into 5 equal parts
        scoring = "f1",
        n_jobs = -1, #switch based on CPU cores
        )
gridSearch.fit(xTrain, yTrain)

bestModel = gridSearch.best_estimator_

print("Best SVC Parameters: ", gridSearch.best_params_)
#===============================
# Model Eval.
#===============================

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


#========================
# Screening
#========================

# Get prediction probabilities for each compound
positiveIndex = list(bestModel.classes_).index(1)
yProb = bestModel.predict_proba(xTest)[:, positiveIndex]

# Create a dataframe for screening results
screeningResults = pd.DataFrame({
    "CID": cidTest.to_numpy(),
    "Actual_Class": yTest.to_numpy(),
    "Predicted_Class": yPred,
    "Probability": yProb
})

# Select compounds predicted as potential inhibitors
potentialInhibitors = screeningResults[
    screeningResults["Predicted_Class"] == 1
].copy()

# Sort compounds by prediction probability
potentialInhibitors = potentialInhibitors.sort_values(
    by="Probability", ascending=False
)

# Add PubChem links for further research
potentialInhibitors["PubChem_URL"] = (
    "https://pubchem.ncbi.nlm.nih.gov/compound/"
    + potentialInhibitors["CID"].astype(str)
)

# Display screening results
print("\nScreening Results:")
print("Total compounds screened:", len(screeningResults))
print("Potential inhibitors:", len(potentialInhibitors))

print("\nTop 10 Potential Inhibitors:")
print(potentialInhibitors.head(10).to_string(index=False))

# Save screening results
screeningResults.to_csv("screening_results.csv", index=False)
potentialInhibitors.to_csv("potential_inhibitors.csv", index=False)

print("\nScreening results saved successfully.")
