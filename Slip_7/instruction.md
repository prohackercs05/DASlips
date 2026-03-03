# Instruction for Slip 7

## Problem Statement

Download the Market basket dataset. Write a python program to read the dataset and display its information. Preprocess the data (drop null values etc.) Convert the categorical values into numeric format. Apply the apriori algorithm on the above dataset to generate the frequent itemsets and association.

## Dataset

- Requires `Market_Basket_Optimisation.csv`.
- If missing, a dummy dataset is generated for demonstration.

## Required Libraries

```bash
pip install pandas mlxtend
```

## How to Run

1. Open `Slip_7.ipynb`.
2. Run cells to load and preprocess data.
3. Observe the frequent itemsets generated.

## Brief Explanation

Uses the **CSV-based Apriori** approach from **Assignment 2**. It handles data cleaning and conversion of large transactional datasets.
