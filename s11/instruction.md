# Instruction for Slip 11

## Problem Statement

Create the following dataset in python & Convert the categorical values into numeric format. Apply the apriori algorithm on the above dataset to generate the frequent itemsets and association rules. Repeat the process with different min_sup values.
TID Items
1 butter, bread, milk
2 butter, flour, milk, sugar
3 butter, eggs, milk, salt
4 eggs
5 butter, flour, milk, salt

## Required Libraries

```bash
pip install pandas mlxtend
```

## Brief Explanation

Uses **TransactionEncoder** for categorical to numeric transformation based on **Assignment 2**.
