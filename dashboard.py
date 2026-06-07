import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Sales Analytics Dashboard", layout="wide")

df = pd.read_csv("Sample-Superstore.csv")

df["Order Date"] = pd.to_datetime(df["Order Date"])

st.title("📊 Sales Analytics Dashboard")

st.markdown("Interactive dashboard built using the Superstore Sales Dataset")

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Total Profit", f"${total_profit:,.0f}")
col3.metric("Total Orders", total_orders)

st.divider()

sales_trend = (
    df.groupby("Order Date")["Sales"]
    .sum()
    .reset_index()
)

fig1 = px.line(
    sales_trend,
    x="Order Date",
    y="Sales",
    title="Sales Trend Over Time"
)

st.plotly_chart(fig1, use_container_width=True)

sales_region = (
    df.groupby("Region")["Sales"]
    .sum()
    .reset_index()
)

fig2 = px.bar(
    sales_region,
    x="Region",
    y="Sales",
    title="Sales by Region"
)

st.plotly_chart(fig2, use_container_width=True)

profit_category = (
    df.groupby("Category")["Profit"]
    .sum()
    .reset_index()
)

fig3 = px.pie(
    profit_category,
    names="Category",
    values="Profit",
    title="Profit by Category"
)

st.plotly_chart(fig3, use_container_width=True)

top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig4 = px.bar(
    top_products,
    x="Sales",
    y="Product Name",
    orientation="h",
    title="Top 10 Products by Sales"
)

st.plotly_chart(fig4, use_container_width=True)

fig5 = px.scatter(
    df,
    x="Discount",
    y="Profit",
    color="Category",
    title="Discount vs Profit"
)

st.plotly_chart(fig5, use_container_width=True)

st.subheader("Key Insights")

st.write("""
• Analyze which regions generate the highest sales.

• Compare profitability across categories.

• Identify best-selling products.

• Observe how discounts affect profits.

• Track sales performance over time.
""")