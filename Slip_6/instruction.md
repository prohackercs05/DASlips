# Instruction for Slip 6

## Problem Statement

Create the following dataset in python & Convert the categorical values into numeric format. Apply the apriori algorithm on the above dataset to generate the frequent itemsets and association rules. Repeat the process with different min_sup values.
TID | Items
1 | Bread, Milk
2 | Bread, Diaper, Beer, Eggs
3 | Milk, Diaper, Beer, Coke
4 | Bread, Milk, Diaper, Beer
5 | Bread, Milk, Diaper, Coke

## Required Libraries

```bash
pip install pandas mlxtend
```

## How to Run

1. Open `Slip_6.ipynb`.
2. Run the cells to create the transaction list and encode it.
3. The Apriori algorithm will run with multiple `min_support` values.

## Brief Explanation

Uses **TransactionEncoder** and **apriori** from `mlxtend` as demonstrated in **Assignment 2** of `DataAnalytics.md`.
