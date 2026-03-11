# Instruction for Slip 1

## Problem Statement

Create ‘Position_Salaries’ Data set. Build a linear regression model by identifying independent and target variable. Split the variables into training and testing sets. then divide the training and testing sets into a 7:3 ratio, respectively and print them. Build a simple linear regression model.

## Dataset

- A synthetic dataset `Position_Salaries.csv` is generated within the notebook.
- It contains columns: `Level` (Independent) and `Salary` (Target).

## Required Libraries

You need to install the following libraries using pip:

```bash
pip install pandas numpy matplotlib scikit-learn
```

## How to Run

1. Open `Slip_1.ipynb` in Jupyter Notebook or VS Code.
2. Run the first cell to generate the dataset.
3. Run the subsequent cells to perform linear regression analysis.
4. Observe the 7:3 split output and the regression visualizations.

## Brief Explanation

This program demonstrates **Simple Linear Regression** based on **DEMO 1** of `DataAnalytics.md`. It models the relationship between a position level and the salary, evaluates the model using R2 score, and visualizes the results.
