
import streamlit as st
import pandas as pd
import plotly.express as px

from db_connection import run_query

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="Retail Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# THEME
# --------------------------------------------------
st.markdown("""
<style>
    .stApp {
        background-color: #0E1117;
        color: #E8EAF0;
    }

    [data-testid="stMetric"] {
        background-color: #171D27;
        border: 1px solid #273244;
        padding: 18px;
        border-radius: 12px;
    }

    [data-testid="stMetricLabel"] {
        color: #A8B3C7;
    }

    [data-testid="stMetricValue"] {
        color: #FFFFFF;
    }

    h1, h2, h3 {
        color: #F1F5F9;
    }
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HEADER
# --------------------------------------------------
st.title("📊 Retail Sales & Customer Analytics")
st.caption("Sales performance | Customer insights | Product analytics")

# --------------------------------------------------
# LOAD FILTER OPTIONS
# --------------------------------------------------
date_range = run_query("""
    SELECT MIN(order_date)::date AS min_date,
           MAX(order_date)::date AS max_date
    FROM orders
""")

category_df = run_query("""
    SELECT DISTINCT category
    FROM products
    WHERE category IS NOT NULL
    ORDER BY category
""")

city_df = run_query("""
    SELECT DISTINCT shipping_city
    FROM orders
    WHERE shipping_city IS NOT NULL
    ORDER BY shipping_city
""")

min_date = date_range.iloc[0]["min_date"]
max_date = date_range.iloc[0]["max_date"]

# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------
st.sidebar.header("Dashboard Filters")

selected_dates = st.sidebar.date_input(
    "Order date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

selected_categories = st.sidebar.multiselect(
    "Product Category",
    options=category_df["category"].tolist(),
    default=category_df["category"].tolist()
)

selected_cities = st.sidebar.multiselect(
    "Shipping City",
    options=city_df["shipping_city"].tolist(),
    default=city_df["shipping_city"].tolist()
)

# Validate date selection
if len(selected_dates) != 2:
    st.warning("Please select both a start date and an end date.")
    st.stop()

start_date, end_date = selected_dates

if start_date > end_date:
    st.warning("Start date cannot be after end date.")
    st.stop()

# --------------------------------------------------
# BUILD FILTER CONDITIONS
# --------------------------------------------------
conditions = [
    "o.order_date >= :start_date",
    "o.order_date < (CAST(:end_date AS DATE) + INTERVAL '1 day')"
]

params = {
    "start_date": start_date,
    "end_date": end_date
}

if selected_categories:
    conditions.append("p.category = ANY(:categories)")
    params["categories"] = selected_categories
else:
    conditions.append("1 = 0")

if selected_cities:
    conditions.append("o.shipping_city = ANY(:cities)")
    params["cities"] = selected_cities
else:
    conditions.append("1 = 0")

where_clause = " AND ".join(conditions)

# --------------------------------------------------
# KPI QUERY
# --------------------------------------------------
kpi_query = f"""
    SELECT
        COALESCE(SUM(oi.quantity * oi.unit_price), 0) AS revenue,
        COUNT(DISTINCT o.order_id) AS total_orders,
        COUNT(DISTINCT o.customer_id) AS total_customers,
        COALESCE(SUM(oi.quantity * oi.unit_price), 0)
        / NULLIF(COUNT(DISTINCT o.order_id), 0) AS average_order_value
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    JOIN products p ON oi.product_id = p.product_id
    WHERE {where_clause}
"""

kpis = run_query(kpi_query, params)
revenue = float(kpis.iloc[0]["revenue"] or 0)
total_orders = int(kpis.iloc[0]["total_orders"] or 0)
total_customers = int(kpis.iloc[0]["total_customers"] or 0)
aov = float(kpis.iloc[0]["average_order_value"] or 0)

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Revenue", f"₹{revenue:,.2f}")
col2.metric("🛒 Orders", f"{total_orders:,}")
col3.metric("👥 Customers", f"{total_customers:,}")
col4.metric("📦 Average Order Value", f"₹{aov:,.2f}")

st.divider()

# --------------------------------------------------
# MONTHLY REVENUE TREND
# --------------------------------------------------
monthly_query = f"""
    SELECT
        DATE_TRUNC('month', o.order_date)::date AS sales_month,
        SUM(oi.quantity * oi.unit_price) AS monthly_revenue
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    JOIN products p ON oi.product_id = p.product_id
    WHERE {where_clause}
    GROUP BY sales_month
    ORDER BY sales_month
"""

monthly_df = run_query(monthly_query, params)

st.subheader("📈 Monthly Revenue Trend")

if not monthly_df.empty:
    fig_monthly = px.line(
        monthly_df,
        x="sales_month",
        y="monthly_revenue",
        markers=True,
        template="plotly_dark"
    )

    fig_monthly.update_layout(
        paper_bgcolor="#0E1117",
        plot_bgcolor="#171D27",
        font_color="#E8EAF0",
        xaxis_title="Month",
        yaxis_title="Revenue",
        margin=dict(l=20, r=20, t=30, b=20)
    )

    st.plotly_chart(fig_monthly, use_container_width=True)
else:
    st.info("No sales data found for the selected filters.")

# --------------------------------------------------
# CATEGORY AND PRODUCT ANALYSIS
# --------------------------------------------------
left, right = st.columns(2)

# Category Revenue
category_query = f"""
    SELECT
        p.category,
        SUM(oi.quantity * oi.unit_price) AS category_revenue
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    JOIN products p ON oi.product_id = p.product_id
    WHERE {where_clause}
    GROUP BY p.category
    ORDER BY category_revenue DESC
"""

category_sales = run_query(category_query, params)

with left:
    st.subheader("🗂️ Revenue by Category")

    if not category_sales.empty:
        fig_category = px.pie(
            category_sales,
            names="category",
            values="category_revenue",
            hole=0.55,
            template="plotly_dark"
        )

        fig_category.update_layout(
            paper_bgcolor="#0E1117",
            font_color="#E8EAF0"
        )

        st.plotly_chart(fig_category, use_container_width=True)

# Top Products
product_query = f"""
    SELECT
        p.product_name,
        SUM(oi.quantity) AS units_sold,
        SUM(oi.quantity * oi.unit_price) AS product_revenue
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    JOIN products p ON oi.product_id = p.product_id
    WHERE {where_clause}
    GROUP BY p.product_name
    ORDER BY product_revenue DESC
    LIMIT 10
"""

top_products = run_query(product_query, params)

with right:
    st.subheader("🏆 Top 10 Products")

    if not top_products.empty:
        fig_products = px.bar(
            top_products.sort_values("product_revenue"),
            x="product_revenue",
            y="product_name",
            orientation="h",
            template="plotly_dark"
        )

        fig_products.update_layout(
            paper_bgcolor="#0E1117",
            plot_bgcolor="#171D27",
            font_color="#E8EAF0",
            xaxis_title="Revenue",
            yaxis_title="Product",
            margin=dict(l=10, r=10, t=30, b=20)
        )

        st.plotly_chart(fig_products, use_container_width=True)

st.divider()

# --------------------------------------------------
# CITY SALES
# --------------------------------------------------
city_query = f"""
    SELECT
        o.shipping_city,
        SUM(oi.quantity * oi.unit_price) AS city_revenue,
        COUNT(DISTINCT o.order_id) AS total_orders
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    JOIN products p ON oi.product_id = p.product_id
    WHERE {where_clause}
    GROUP BY o.shipping_city
    ORDER BY city_revenue DESC
"""

city_sales = run_query(city_query, params)

st.subheader("🌎 Sales by City")

if not city_sales.empty:
    fig_city = px.bar(
        city_sales,
        x="shipping_city",
        y="city_revenue",
        template="plotly_dark"
    )

    fig_city.update_layout(
        paper_bgcolor="#0E1117",
        plot_bgcolor="#171D27",
        font_color="#E8EAF0",
        xaxis_title="City",
        yaxis_title="Revenue"
    )

    st.plotly_chart(fig_city, use_container_width=True)

# --------------------------------------------------
# PAYMENT ANALYSIS
# --------------------------------------------------
payment_query = """
    SELECT
        payment_status,
        COUNT(*) AS transactions,
        SUM(amount) AS payment_amount
    FROM payments p
    JOIN orders o ON p.order_id = o.order_id
    WHERE o.order_date >= :start_date
      AND o.order_date < (CAST(:end_date AS DATE) + INTERVAL '1 day')
    GROUP BY payment_status
    ORDER BY transactions DESC
"""

payment_df = run_query(payment_query, {
    "start_date": start_date,
    "end_date": end_date
})

st.subheader("💳 Payment Status")

if not payment_df.empty:
    fig_payment = px.bar(
        payment_df,
        x="payment_status",
        y="transactions",
        color="payment_status",
        template="plotly_dark"
    )

    fig_payment.update_layout(
        paper_bgcolor="#0E1117",
        plot_bgcolor="#171D27",
        font_color="#E8EAF0",
        xaxis_title="Payment Status",
        yaxis_title="Transactions"
    )

    st.plotly_chart(fig_payment, use_container_width=True)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.divider()
st.caption("Retail Sales & Customer Analytics | PostgreSQL + Python + Streamlit")
