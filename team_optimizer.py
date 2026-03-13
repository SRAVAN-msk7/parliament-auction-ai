import pandas as pd
from pulp import *

# Load dataset
df = pd.read_csv("dataset_scored.csv")

# Optimization problem
prob = LpProblem("MP_Team_Selection", LpMaximize)

# Decision variables
x = LpVariable.dicts("MP", df.index, 0, 1, LpBinary)

# Objective: maximize PPS
prob += lpSum(df.loc[i, "PPS"] * x[i] for i in df.index)

# Budget constraint
prob += lpSum(df.loc[i, "Price"] * x[i] for i in df.index) <= 500

# Select exactly 10 MPs
prob += lpSum(x[i] for i in df.index) == 10

# Solve
prob.solve()

# Selected MPs
selected = df[[x[i].value() == 1 for i in df.index]]

print("\nSelected Team:")
print(selected[["Name","Party","State","Price","PPS"]])

print("\nTotal Cost:", selected["Price"].sum())
print("Total Score:", selected["PPS"].sum())

# Save output
selected.to_csv("selected_team.csv", index=False)