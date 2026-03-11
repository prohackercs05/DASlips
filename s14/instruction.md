# Instruction for Slip 14

## Problem Statement

Create the following dataset in python & Convert the categorical values into numeric format. Apply the apriori algorithm on the above dataset to generate the frequent itemsets and association rules. Repeat the process with different min_sup values.
TID Items
1 {Apple , Mango , Banana}
2 {Mango , Banana , Cabbage , Carrots}
3 {Mango , Banana ,Carrots}
4 {Mango , Carrots}

## Required Libraries

```bash
pip install pandas mlxtend
```

## Brief Explanation

Implementation of Apriori for Fruit/Veg transactions using **TransactionEncoder** from **Assignment 2**.
