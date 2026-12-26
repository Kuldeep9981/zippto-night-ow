

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(
    page_title="Zippto Night Owl Analytics",
    page_icon="🌙",
    layout="wide"
)

# ---------------- PROFESSIONAL DASHBOARD THEME ----------------


st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #f1f5f9, #e8eef7);
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Dashboard title */
.main-title {
    text-align: center;
    color: #142d4e;
    font-size: 38px;
    font-weight: 800;
    margin-bottom: 5px;
}

.main-subtitle {
    text-align: center;
    color: #64748b;
    font-size: 16px;
    margin-bottom: 30px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #142d4e;
}

/* Sidebar labels and headings */
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] p {
    color: white !important;
}


/* Dropdown selected value */
section[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #ffffff !important;
    border: 1px solid #cbd5e1 !important;
}

/* Selected text: All Cities / All Periods */
section[data-testid="stSidebar"] [data-baseweb="select"] [class*="singleValue"] {
    color: #142d4e !important;
    -webkit-text-fill-color: #142d4e !important;
}

/* Dropdown input text */
section[data-testid="stSidebar"] [data-baseweb="select"] input {
    color: #142d4e !important;
    -webkit-text-fill-color: #142d4e !important;
}

/* Dropdown arrow */
section[data-testid="stSidebar"] [data-baseweb="select"] svg {
    fill: #142d4e !important;
    color: #142d4e !important;
}

/* Dropdown menu */
div[role="listbox"] {
    background-color: #ffffff !important;
}

div[role="listbox"] [role="option"] {
    color: #142d4e !important;
    background-color: #ffffff !important;
}

div[role="listbox"] [role="option"]:hover {
    background-color: #e8eef7 !important;
}


/* KPI cards */
div[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #dbe4f0;
    padding: 20px 15px;
    border-radius: 14px;
    box-shadow: 0 4px 12px rgba(15, 23, 42, 0.07);
}

/* KPI labels */
div[data-testid="stMetricLabel"] {
    color: #64748b;
    font-weight: 600;
}

/* KPI values */
div[data-testid="stMetricValue"] {
    color: #142d4e;
    font-size: clamp(19px, 2vw, 28px);
    font-weight: 750;
}

/* Section headings */
h2, h3 {
    color: #142d4e !important;
    font-weight: 700 !important;
}

/* Charts and tables */
div[data-testid="stPlotlyChart"],
div[data-testid="stDataFrame"] {
    background-color: white;
    border-radius: 12px;
    padding: 10px;
}

/* Info boxes */
div[data-testid="stAlert"] {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# Centered dashboard title
st.markdown(
    '<div class="main-title">🌙 Zippto Night Owl Analytics</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="main-subtitle">Night-Time Operations | Unit Economics | Customer Behaviour | Experiment Analysis</div>',
    unsafe_allow_html=True
)

# Load dataset
orders = pd.read_csv(
    "data/processed/orders_clean.csv",
    parse_dates=["created_at"]
)

orders_all = orders.copy()
# Load supporting datasets
rider_cost = pd.read_csv(
    "data/processed/cost_rider_by_hour.csv"
)

stores = pd.read_csv(
    "data/processed/stores.csv"
)

experiment = pd.read_csv(
    "data/processed/experiment_assignment.csv",
    parse_dates=["assigned_at"]
)

# Classify orders into Night and Day
orders["hour"] = orders["created_at"].dt.hour

orders["period"] = np.where(
    orders["hour"].between(0, 3),
    "Night",
    "Day"
)
st.sidebar.header("Dashboard Filters")

# City filter
city_options = ["All Cities"] + sorted(orders["city"].dropna().unique().tolist())

selected_city = st.sidebar.selectbox(
    "Select City",
    city_options
)

# Period filter
selected_period = st.sidebar.selectbox(
    "Select Period",
    ["All Periods", "Day", "Night"]
)

# Apply filters
filtered_orders = orders.copy()

if selected_city != "All Cities":
    filtered_orders = filtered_orders[
        filtered_orders["city"] == selected_city
    ]

if selected_period != "All Periods":
    filtered_orders = filtered_orders[
        filtered_orders["period"] == selected_period
    ]

# Use filtered data for dashboard calculations
orders = filtered_orders.copy()


# Filter delivered orders since launch
orders = orders[
    (orders["created_at"] >= "2026-09-28") &
    (orders["status"] == "DELIVERED")
].copy()

# Classify Night and Day
orders["hour"] = orders["created_at"].dt.hour

orders["period"] = np.where(
    orders["hour"].between(0, 3),
    "Night",
    "Day"
)

# Calculate KPIs
total_orders = len(orders)

net_revenue = (
    0.22 * (orders["gmv"] - orders["discount"])
    + orders["delivery_fee"]
).sum()

aov = orders["gmv"].mean()

night_orders = orders[orders["period"] == "Night"]

night_share = len(night_orders) / total_orders * 100

total_customers = orders["customer_id"].nunique()

# KPI Cards
st.subheader("Business Overview")

col1, col2, col3, col4, col5 = st.columns([1, 1.2, 1, 1, 1])

col1.metric("Delivered Orders", f"{total_orders:,}")
col2.metric("Net Revenue", f"₹{net_revenue:,.0f}")
col3.metric("Average Order Value", f"₹{aov:,.2f}")
col4.metric("Night Order Share", f"{night_share:.2f}%")
col5.metric("Unique Customers", f"{total_customers:,}")


st.divider()

st.subheader("Night vs Day Performance")

# Group data by period
period_summary = orders.groupby("period").agg(
    total_orders=("order_id", "count"),
    total_gmv=("gmv", "sum"),
    net_revenue=(
        "gmv",
        lambda x: (
            0.22 * (
                orders.loc[x.index, "gmv"]
                - orders.loc[x.index, "discount"]
            )
            + orders.loc[x.index, "delivery_fee"]
        ).sum()
    )
).reset_index()

# Two chart columns
col1, col2 = st.columns(2)

with col1:
    fig_orders = px.bar(
        period_summary,
        x="period",
        y="total_orders",
        color="period",
        text_auto=",",
        title="Delivered Orders: Night vs Day"
    )

    st.plotly_chart(fig_orders, use_container_width=True)

with col2:
    fig_revenue = px.bar(
        period_summary,
        x="period",
        y="net_revenue",
        color="period",
        text_auto=".2s",
        title="Net Revenue: Night vs Day"
    )

    st.plotly_chart(fig_revenue, use_container_width=True)

st.dataframe(period_summary, use_container_width=True)


st.divider()

st.subheader("💰 Night vs Day Profitability")

# Merge hourly rider costs
orders_margin = orders.merge(
    rider_cost,
    on="hour",
    how="left"
)

# Calculate net revenue
orders_margin["net_revenue"] = (
    0.22 * (
        orders_margin["gmv"] - orders_margin["discount"]
    )
    + orders_margin["delivery_fee"]
)

# Calculate operating costs
orders_margin["packaging_cost"] = 7

orders_margin["contribution_before_store"] = (
    orders_margin["net_revenue"]
    - orders_margin["rider_cost_per_order"]
    - orders_margin["packaging_cost"]
)

# Identify night-enabled stores
night_stores = stores[
    stores["night_enabled"].astype(str).str.lower().isin(
        ["true", "1", "yes"]
    )
]

# Calculate calendar nights since launch
start_date = pd.Timestamp("2026-09-28")
end_date = orders_margin["created_at"].max().normalize()

total_nights = len(
    pd.date_range(start_date, end_date, freq="D")
)

# Fixed night store cost, including zero-order nights
store_cost_per_night = 2300

total_store_cost = (
    len(night_stores) * total_nights * store_cost_per_night
)

# Summarize by Night and Day
profit_summary = orders_margin.groupby("period").agg(
    total_orders=("order_id", "count"),
    net_revenue=("net_revenue", "sum"),
    rider_cost=("rider_cost_per_order", "sum"),
    packaging_cost=("packaging_cost", "sum"),
    contribution_before_store=("contribution_before_store", "sum")
).reset_index()

# Apply fixed store cost to Night
profit_summary["store_cost"] = np.where(
    profit_summary["period"] == "Night",
    total_store_cost,
    0
)

profit_summary["final_contribution"] = (
    profit_summary["contribution_before_store"]
    - profit_summary["store_cost"]
)

profit_summary["contribution_per_order"] = (
    profit_summary["final_contribution"]
    / profit_summary["total_orders"]
)

# Display results
st.write("Night-enabled stores:", len(night_stores))
st.write("Calendar nights:", total_nights)
st.write("Total fixed night store cost:", f"₹{total_store_cost:,.0f}")

st.dataframe(
    profit_summary.round(2),
    use_container_width=True
)

# Profitability chart
fig_profit = px.bar(
    profit_summary,
    x="period",
    y="final_contribution",
    color="period",
    text_auto=".2s",
    title="Final Contribution: Night vs Day"
)

st.plotly_chart(fig_profit, use_container_width=True)


st.divider()

st.subheader("🌃 City-wise Night Profitability")

# Filter night orders
night_margin = orders_margin[
    orders_margin["period"] == "Night"
].copy()

# Calculate contribution by city
city_margin = night_margin.groupby("city").agg(
    total_orders=("order_id", "count"),
    net_revenue=("net_revenue", "sum"),
    rider_cost=("rider_cost_per_order", "sum"),
    packaging_cost=("packaging_cost", "sum"),
    contribution_before_store=("contribution_before_store", "sum")
).reset_index()

# Count night-enabled stores in each city
city_store_count = (
    night_stores.groupby("city")["store_id"]
    .nunique()
    .reset_index(name="night_enabled_stores")
)

city_margin = city_margin.merge(
    city_store_count,
    on="city",
    how="left"
)

city_margin["night_enabled_stores"] = (
    city_margin["night_enabled_stores"].fillna(0)
)

# Allocate fixed store costs
city_margin["store_cost"] = (
    city_margin["night_enabled_stores"] * 57 * 2300
)

city_margin["final_contribution"] = (
    city_margin["contribution_before_store"]
    - city_margin["store_cost"]
)

city_margin["contribution_per_order"] = (
    city_margin["final_contribution"]
    / city_margin["total_orders"]
)

# Display city-wise results
st.dataframe(
    city_margin.round(2),
    use_container_width=True
)

# City-wise profitability chart
fig_city = px.bar(
    city_margin,
    x="city",
    y="final_contribution",
    color="final_contribution",
    text_auto=".2s",
    title="Night Contribution by City"
)

st.plotly_chart(fig_city, use_container_width=True)


st.divider()

st.subheader("Hourly Performance Analysis")

hourly_summary = orders_margin.groupby("hour").agg(
    total_orders=("order_id", "count"),
    net_revenue=("net_revenue", "sum"),
    contribution=("contribution_before_store", "sum")
).reset_index()

col1, col2 = st.columns(2)

with col1:
    fig_hourly_orders = px.bar(
        hourly_summary,
        x="hour",
        y="total_orders",
        title="Order Volume by Hour",
        labels={
            "hour": "Hour of Day",
            "total_orders": "Total Orders"
        }
    )

    st.plotly_chart(
        fig_hourly_orders,
        use_container_width=True
    )

with col2:
    fig_hourly_margin = px.line(
        hourly_summary,
        x="hour",
        y="contribution",
        markers=True,
        title="Contribution by Hour",
        labels={
            "hour": "Hour of Day",
            "contribution": "Contribution (₹)"
        }
    )

    st.plotly_chart(
        fig_hourly_margin,
        use_container_width=True
    )

st.dataframe(hourly_summary, use_container_width=True)

st.header("Experiment Analysis: Control vs Free Delivery")

# Keep delivered night orders after the experiment assignment date
experiment_orders = orders_all[
    (orders_all["status"] == "DELIVERED") &
    (orders_all["created_at"].dt.hour.between(0, 3)) &
    (orders_all["created_at"] >= pd.Timestamp("2026-09-28"))
].copy()

# Match orders with customer experiment assignments
experiment_orders = experiment_orders.merge(
    experiment,
    on="customer_id",
    how="inner"
)

# Keep orders placed on or after the assignment date
experiment_orders = experiment_orders[
    experiment_orders["created_at"].dt.normalize() >=
    experiment_orders["assigned_at"].dt.normalize()
].copy()

# Calculate order-level contribution
experiment_orders = experiment_orders.merge(
    rider_cost,
    left_on=experiment_orders["created_at"].dt.hour,
    right_on="hour",
    how="left"
)

experiment_orders["net_revenue"] = (
    0.22 * (experiment_orders["gmv"] - experiment_orders["discount"])
    + experiment_orders["delivery_fee"]
)

experiment_orders["contribution"] = (
    experiment_orders["net_revenue"]
    - experiment_orders["rider_cost_per_order"]
    - 7
)

# Customer-level metrics, including customers with zero orders
customer_metrics = (
    experiment_orders.groupby(
        ["customer_id", "experiment_group"]
    )
    .agg(
        night_orders=("order_id", "count"),
        total_gmv=("gmv", "sum"),
        total_contribution=("contribution", "sum")
    )
    .reset_index()
)

customer_metrics = experiment.merge(
    customer_metrics,
    on=["customer_id", "experiment_group"],
    how="left"
).fillna({
    "night_orders": 0,
    "total_gmv": 0,
    "total_contribution": 0
})

# Group-level experiment summary
experiment_summary = customer_metrics.groupby(
    "experiment_group"
).agg(
    assigned_customers=("customer_id", "nunique"),
    converted_customers=("night_orders", lambda x: (x > 0).sum()),
    total_orders=("night_orders", "sum"),
    total_gmv=("total_gmv", "sum"),
    total_contribution=("total_contribution", "sum")
).reset_index()

experiment_summary["conversion_rate"] = (
    experiment_summary["converted_customers"] /
    experiment_summary["assigned_customers"] * 100
)

experiment_summary["avg_orders_per_customer"] = (
    experiment_summary["total_orders"] /
    experiment_summary["assigned_customers"]
)

experiment_summary["aov"] = (
    experiment_summary["total_gmv"] /
    experiment_summary["total_orders"]
)

experiment_summary["contribution_per_customer"] = (
    experiment_summary["total_contribution"] /
    experiment_summary["assigned_customers"]
)

st.dataframe(
    experiment_summary.round(2),
    use_container_width=True
)
st.subheader("1. Night Customer Conversion Rate")

fig_conversion = px.bar(
    experiment_summary,
    x="experiment_group",
    y="conversion_rate",
    color="experiment_group",
    text_auto=".2f",
    title="Control vs Free Delivery"
)

fig_conversion.update_layout(
    xaxis_title="Experiment Group",
    yaxis_title="Conversion Rate (%)",
    showlegend=False
)

st.plotly_chart(fig_conversion, use_container_width=True)
st.subheader("2. Contribution per Assigned Customer")

fig_contribution = px.bar(
    experiment_summary,
    x="experiment_group",
    y="contribution_per_customer",
    color="experiment_group",
    text_auto=".2f",
    title="Contribution per Customer"
)

fig_contribution.update_layout(
    xaxis_title="Experiment Group",
    yaxis_title="Contribution (₹)",
    showlegend=False
)

st.plotly_chart(fig_contribution, use_container_width=True)

st.header("Business Insights & Recommendations")

st.subheader("Key Findings")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Night Order Share",
        "16.89%"
    )

    st.metric(
        "Night Contribution per Order",
        "₹-22.78"
    )

    st.metric(
        "Night Refund Rate",
        "4.62%"
    )

with col2:
    st.metric(
        "Night Repeat Customer Rate",
        "85.72%"
    )

    st.metric(
        "Day Contribution per Order",
        "₹97.17"
    )

    st.metric(
        "Free Delivery Contribution Impact",
        "₹-12.48/customer"
    )

st.divider()

st.subheader("Business Recommendations")

st.markdown("""
### 1. Review Night Operations
Night operations are currently loss-making after allocating fixed store costs.

### 2. Prioritize Bengaluru
Bengaluru is closest to night-time profitability, with a loss of only ₹2.68 per order.

### 3. Avoid Blanket Free Delivery
Free delivery increases order frequency but significantly reduces contribution per customer.

### 4. Introduce Targeted Offers
Test minimum basket values and targeted promotions instead of offering free delivery to everyone.

### 5. Monitor Refunds
Night refund rate is 4.62%, compared with 2.99% during the day.
Investigate the reasons behind the higher night refund rate.
""")

st.info(
    "Overall Recommendation: Improve night-time unit economics before expanding night operations."
)
st.divider()

st.subheader("Dataset Preview")
st.dataframe(orders.head(10), use_container_width=True)


