# 1. IMPORT LIBRARIES
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("Libraries imported successfully ✅")


# 2. READ DATASET (CSV)
df = pd.read_csv("dataset.csv")
print("\nDataset Loaded:\n", df)


# 3. BASIC OPERATIONS
total_expense = df['amount'].sum()
average_expense = df['amount'].mean()

print("\nTotal Expense:", total_expense)
print("Average Expense:", average_expense)


# 4. FOR LOOP + IF CONDITION (CATEGORY CHECK)
print("\nExpense Categories:")
for i in df['category']:
    if i == "food":
        print("Food expense detected 🍔")
    elif i == "travel":
        print("Travel expense detected 🚗")
    else:
        print("Other expense detected 🎮")


# 5. NUMPY FILE HANDLING
amount_array = df['amount'].values
np.save("amounts.npy", amount_array)

loaded_array = np.load("amounts.npy")
print("\nNumPy Array Loaded:", loaded_array)


# 6. PANDAS DATAFRAME OPERATIONS
print("\nFirst 5 Rows:\n", df.head())
print("\nData Info:\n")
print(df.info())


# 7. EDA (EXPLORATORY DATA ANALYSIS)
print("\nStatistical Summary:\n", df.describe())

print("\nCategory-wise Expense:")
category_sum = df.groupby('category')['amount'].sum()
print(category_sum)


# 8. DATA CLEANING
df.drop_duplicates(inplace=True)
df['amount'] = df['amount'].fillna(df['amount'].mean())

print("\nData after cleaning:\n", df)


# 9. AGGREGATION
print("\nMaximum Expense:", df['amount'].max())
print("Minimum Expense:", df['amount'].min())


# 10. VISUALIZATION (MATPLOTLIB)
category_sum.plot(kind='bar')

plt.title("Category-wise Expenses")
plt.xlabel("Category")
plt.ylabel("Amount")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()