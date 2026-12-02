import streamlit as st
import pandas as pd
import plotly.express as px
st.set_page_config(page_title="Executive BI Dashboard", layout="wide")
st.title("Executive BI Dashboard")
df = pd.read_csv("data/SampleSuperstore.csv")
st.write(df.columns.tolist())
df = df.drop_duplicates()
st.sidebar.header("Dashboard Filters")
region_options = ["All"] + sorted(df["Region"].unique().tolist())
selected_region = st.sidebar.selectbox("Select Region", region_options)


# Category Filter
category_options = ["All"] + sorted(df["Category"].unique().tolist())
selected_category = st.sidebar.selectbox("Select Category", category_options)

# Segment Filter
segment_options = ["All"] + sorted(df["Segment"].unique().tolist())
selected_segment = st.sidebar.selectbox("Select Segment", segment_options)

# Apply Filters
# Apply Filters
if selected_region != "All":
    df = df[df["Region"] == selected_region]

if selected_category != "All":
    df = df[df["Category"] == selected_category]

if selected_segment != "All":
    df = df[df["Segment"] == selected_segment]

# Empty State
if df.empty:
    st.warning("No data available for the selected filters. Please change your selection.")
    st.stop()




st.subheader("Key Performance Indicators")
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_quantity = df["Quantity"].sum()
avg_discount = df["Discount"].mean()
profit_margin = (total_profit / total_sales) * 100

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Total Quantity", f"{total_quantity:,}")
col4.metric("Average Discount", f"{avg_discount * 100:.2f}%")
col5.metric("Profit Margin", f"{profit_margin:.2f}%")
st.write("Dashboard is working!")
st.subheader("Sales by Category")

category_sales = df.groupby("Category")["Sales"].sum().reset_index()

fig = px.bar(category_sales, x="Category", y="Sales",
             title="Total Sales by Category",
             color="Category")

st.plotly_chart(fig, use_container_width=True)
st.subheader("Profit by Category")

category_profit = df.groupby("Category")["Profit"].sum().reset_index()

fig2 = px.bar(category_profit, x="Category", y="Profit",
              title="Total Profit by Category",
              color="Category")

st.plotly_chart(fig2, use_container_width=True)
st.subheader("Sales by Region")

region_sales = df.groupby("Region")["Sales"].sum().reset_index()

fig3 = px.pie(region_sales, names="Region", values="Sales",
              title="Sales Distribution by Region")

st.plotly_chart(fig3, use_container_width=True)
st.subheader("Sales by Sub-Category")
subcat_sales = df.groupby("Sub-Category")["Sales"].sum().reset_index()
fig4 = px.bar(
    subcat_sales,
    x="Sub-Category",
    y="Sales",
    title="Total Sales by Sub-Category"
)
st.plotly_chart(fig4, use_container_width=True)

# Automated Insights
st.header("Automated Insights")

best_category = df.groupby("Category")["Sales"].sum().idxmax()
best_region = df.groupby("Region")["Sales"].sum().idxmax()
best_subcategory = df.groupby("Sub-Category")["Sales"].sum().idxmax()

st.write(f"Best Performing Category: {best_category}")
st.write(f"Best Performing Region: {best_region}")
st.write(f"Top Sub-Category: {best_subcategory}")

total_profit = df["Profit"].sum()

if total_profit > 0:
    st.success("The selected business segments are generating positive profit.")
else:
    st.warning("The selected business segments are generating a loss.")

# CSV Download
st.header("Download Data")

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Data",
    data=csv,
    file_name="filtered_superstore_data.csv",
    mime="text/csv"
)
