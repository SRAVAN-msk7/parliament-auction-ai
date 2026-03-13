import streamlit as st
import pandas as pd
from pulp import *

df = pd.read_csv("dataset_scored.csv")

st.title("Parliament Auction Optimizer")

budget = st.slider("Select Budget", 100, 1000, 500)

# Optimization
prob = LpProblem("MP_Team_Selection", LpMaximize)

x = LpVariable.dicts("MP", df.index, 0, 1, LpBinary)

prob += lpSum(df.loc[i, "PPS"] * x[i] for i in df.index)

prob += lpSum(df.loc[i, "Price"] * x[i] for i in df.index) <= budget

prob += lpSum(x[i] for i in df.index) == 10

prob.solve()

selected = df[[x[i].value() == 1 for i in df.index]]

st.subheader("Selected Team")

st.dataframe(selected[["Name","Party","State","Price","PPS"]])

st.write("Total Cost:", selected["Price"].sum())
st.write("Total Score:", selected["PPS"].sum())