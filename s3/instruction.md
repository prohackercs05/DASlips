# Instruction for Slip 3

## Problem Statement

Create ‘User’ Data set having 5 columns namely: User ID, Gender, Age, Estimated Salary and Purchased. Build a logistic regression model that can predict whether on the given parameter a person will buy a car or not.

## Dataset

- `User_Data.csv` (generated in notebook).
- Columns: `User ID`, `Gender`, `Age`, `Estimated Salary`, `Purchased` (0 or 1).

## Required Libraries

```bash
pip install pandas numpy scikit-learn seaborn matplotlib
```

## How to Run

1. Open `Slip_3.ipynb`.
2. Run the code. A heatmap and accuracy score for the logistic model will appear.

## Brief Explanation

This follows **DEMO 3** (Logistic Regression). Since the target `Purchased` is categorical (Yes/No), we use Logistic Regression to classify users based on their age and salary.
