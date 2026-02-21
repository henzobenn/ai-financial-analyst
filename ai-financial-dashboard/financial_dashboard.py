import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.title("AI-Generated Financial Analysis Dashboard")

# AI-like Auto Data Generation
np.random.seed(42)

years = ["2021", "2022", "2023", "2024"]
revenue = np.random.randint(50, 150, 4) * 1e7
expenses = revenue * np.random.uniform(0.6, 0.85, 4)
profit = revenue - expenses

df = pd.DataFrame({
    "Year": years,
    "Revenue": revenue,
    "Expenses": expenses,
    "Profit": profit
})

df["Profit Margin %"] = (df["Profit"] / df["Revenue"]) * 100

# KPIs
st.metric("Total Revenue", f"₹{df['Revenue'].sum()/1e7:.1f} Cr")
st.metric("Avg Profit Margin", f"{df['Profit Margin %'].mean():.1f}%")

# Charts
fig = px.line(df, x="Year", y=["Revenue","Profit"], markers=True)
st.plotly_chart(fig)

# AI Commentary Generator
growth = ((df["Revenue"].iloc[-1] - df["Revenue"].iloc[0]) 
          / df["Revenue"].iloc[0]) * 100

if growth > 20:
    comment = "Strong revenue growth observed with improving profitability."
elif growth > 0:
    comment = "Moderate growth with stable margins."
else:
    comment = "Revenue decline observed; cost optimization required."

st.subheader("AI Financial Insight")
st.write(comment)
