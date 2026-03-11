# Instruction for Slip 5

## Problem Statement

Use the iris dataset. Write a Python program to view some basic statistical details like percentile, mean, std etc. of the species of 'Iris-setosa', 'Iris-versicolor' and 'Iris-virginica'. Apply logistic regression on the dataset to identify different species of Iris flowers given just 4 features: sepal and petal lengths and widths. Find the accuracy of the model.

## Dataset

- Needs `iris.csv` in the folder. (A copy is automatically checked).
- Columns: SepalLengthCm, SepalWidthCm, PetalLengthCm, PetalWidthCm, Species.

## Required Libraries

```bash
pip install pandas numpy scikit-learn seaborn matplotlib
```

## How to Run

1. Ensure the dataset is present.
2. Run `Slip_5.ipynb`.
3. Basic stats for each species will be displayed using `groupby().describe()`.
4. Logistic regression classification accuracy will be printed.

## Brief Explanation

This combines **Statistical Analysis** with **Logistic Regression** (based on **DEMO 3**). It uses features of the flower to predict its subspecies.
