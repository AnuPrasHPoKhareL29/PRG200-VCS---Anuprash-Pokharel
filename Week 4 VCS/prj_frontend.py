import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from sklearn.ensemble import RandomForestRegressor

st.set_page_config(
    page_title="BSCS — Bhatbhateni Analytics Dashboard",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .metric-card {
        background-color: #ffffff;
        border-radius: 10px;
        padding: 15px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

@st.cache_data
def load_and_clean_data(file_path):
    df = pd.read_csv(file_path)
    df = df.drop_duplicates()
    cust_map = df.dropna(subset=['CustomerName']).groupby('CustomerID')['CustomerName'].first().to_dict()
    df['CustomerName'] = df['CustomerName'].fillna(df['CustomerID'].map(cust_map))
    prod_cat_map = df.dropna(subset=['ProductCategory']).groupby('ProductName')['ProductCategory'].first().to_dict()
    df['ProductCategory'] = df['ProductCategory'].fillna(df['ProductName'].map(prod_cat_map))
    df['UnitPrice'] = df['UnitPrice'].fillna(df['TotalAmount'] / df['Quantity'])
    df['PaymentMethod'] = df['PaymentMethod'].fillna('Unknown')
    df['Date'] = pd.to_datetime(df['Date'])
    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.month
    df['MonthName'] = df['Date'].dt.strftime('%b')
    df['YearMonth'] = df['Date'].dt.to_period('M').astype(str)
    df['DayOfWeek'] = df['Date'].dt.day_name()
    df['IsWeekend'] = df['Date'].dt.dayofweek.isin([5, 6]).map({True: 'Weekend', False: 'Weekday'})
    df['City'] = df['Branch'].apply(lambda x: x.split(' - ')[0] if ' - ' in str(x) else x)
    df['Location'] = df['Branch'].apply(lambda x: x.split(' - ')[1] if ' - ' in str(x) else x)
    return df
try:
    df = load_and_clean_data('bhatbhateni_sales.csv')
except FileNotFoundError:
    st.error("⚠️ Data file `bhatbhateni_sales.csv` not found. Please ensure it is in the project root directory.")
    st.stop()

st.sidebar.image("https://img.icons8.com/color/96/000000/shopping-cart.png", width=60)
st.sidebar.title("BSCS Dashboard Filters")
cities = ['All'] + sorted(list(df['City'].unique()))
selected_city = st.sidebar.selectbox("Select City", cities)
if selected_city != 'All':
    filtered_branches = sorted(list(df[df['City'] == selected_city]['Branch'].unique()))
else:
    filtered_branches = sorted(list(df['Branch'].unique()))
branches = ['All'] + filtered_branches
selected_branch = st.sidebar.selectbox("Select Branch", branches)
categories = ['All'] + sorted(list(df['ProductCategory'].unique()))
selected_category = st.sidebar.selectbox("Select Category", categories)
payments = ['All'] + sorted(list(df['PaymentMethod'].unique()))
selected_payment = st.sidebar.selectbox("Select Payment Method", payments)
min_date = df['Date'].min().date()
max_date = df['Date'].max().date()
date_range = st.sidebar.date_input("Date Range", [min_date, max_date], min_value=min_date, max_value=max_date)
df_filtered = df.copy()
if selected_city != 'All':
    df_filtered = df_filtered[df_filtered['City'] == selected_city]
if selected_branch != 'All':
    df_filtered = df_filtered[df_filtered['Branch'] == selected_branch]
if selected_category != 'All':
    df_filtered = df_filtered[df_filtered['ProductCategory'] == selected_category]
if selected_payment != 'All':
    df_filtered = df_filtered[df_filtered['PaymentMethod'] == selected_payment]
if len(date_range) == 2:
    start_date, end_date = date_range
    df_filtered = df_filtered[(df_filtered['Date'].dt.date >= start_date) & (df_filtered['Date'].dt.date <= end_date)]

st.title("🛒 Bhatbhateni Sales Cleaning & Solutions (BSCS)")
st.caption("Interactive Executive Dashboard & Performance Analytics (2025 Sales Data)")
st.markdown("---")

total_revenue = df_filtered['TotalAmount'].sum()
total_txns = len(df_filtered)
avg_basket = df_filtered['TotalAmount'].mean() if total_txns > 0 else 0
unique_custs = df_filtered['CustomerID'].nunique()
col1, col2, col3, col4 = st.columns(4)
col1.metric("💰 Total Revenue", f"NPR {total_revenue:,.2f}")
col2.metric("🛍️ Total Transactions", f"{total_txns:,}")
col3.metric("🧾 Avg Basket Size", f"NPR {avg_basket:,.2f}")
col4.metric("👥 Active Customers", f"{unique_custs:,}")
st.markdown("---")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📈 Revenue Trends", 
    "🏢 Branch & City Performance", 
    "📦 Category & Product Analytics", 
    "💳 Payment Insights",
    "🤖 Sales Value Predictor"
])

with tab1:
    st.subheader("Monthly Revenue Trajectory (2025)")
    monthly_rev = df_filtered.groupby('YearMonth')['TotalAmount'].sum().reset_index()
    fig_monthly = px.line(
        monthly_rev, 
        x='YearMonth', 
        y='TotalAmount', 
        markers=True,
        labels={'YearMonth': 'Month', 'TotalAmount': 'Revenue (NPR)'},
        title="Revenue by Month (Festive Spike Analysis)"
    )
    fig_monthly.update_traces(line_color='#d90429', line_width=3, marker_size=8)
    st.plotly_chart(fig_monthly, use_container_width=True)
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Day of Week Sales Revenue")
        day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        dow_rev = df_filtered.groupby('DayOfWeek')['TotalAmount'].sum().reindex(day_order).reset_index()
        fig_dow = px.bar(
            dow_rev, 
            x='DayOfWeek', 
            y='TotalAmount',
            color='TotalAmount',
            color_continuous_scale='Reds',
            labels={'DayOfWeek': 'Day', 'TotalAmount': 'Revenue (NPR)'}
        )
        st.plotly_chart(fig_dow, use_container_width=True)
    with c2:
        st.subheader("Weekday vs. Weekend Share")
        weekend_rev = df_filtered.groupby('IsWeekend')['TotalAmount'].sum().reset_index()
        fig_weekend = px.pie(
            weekend_rev, 
            names='IsWeekend', 
            values='TotalAmount',
            hole=0.4,
            color_discrete_sequence=['#2b2d42', '#d90429']
        )
        st.plotly_chart(fig_weekend, use_container_width=True)

with tab2:
    col_b1, col_b2 = st.columns(2)
    with col_b1:
        st.subheader("Top Revenue Cities")
        city_rev = df_filtered.groupby('City')['TotalAmount'].sum().reset_index().sort_values(by='TotalAmount', ascending=True)
        fig_city = px.bar(
            city_rev, 
            y='City', 
            x='TotalAmount', 
            orientation='h',
            color='TotalAmount',
            color_continuous_scale='Blues',
            labels={'TotalAmount': 'Revenue (NPR)'}
        )
        st.plotly_chart(fig_city, use_container_width=True)
    with col_b2:
        st.subheader("Branch Performance Ranking")
        branch_rev = df_filtered.groupby('Branch')['TotalAmount'].sum().reset_index().sort_values(by='TotalAmount', ascending=True)
        fig_branch = px.bar(
            branch_rev, 
            y='Branch', 
            x='TotalAmount', 
            orientation='h',
            color='TotalAmount',
            color_continuous_scale='Viridis',
            labels={'TotalAmount': 'Revenue (NPR)'}
        )
        st.plotly_chart(fig_branch, use_container_width=True)

with tab3:
    st.subheader("Product Category Revenue Breakdown")
    cat_rev = df_filtered.groupby('ProductCategory').agg(
        Total_Revenue=('TotalAmount', 'sum'),
        Total_Volume=('Quantity', 'sum'),
        Transactions=('TransactionID', 'count')
    ).reset_index().sort_values(by='Total_Revenue', ascending=False)
    fig_cat = px.bar(
        cat_rev, 
        x='ProductCategory', 
        y='Total_Revenue',
        color='ProductCategory',
        text_auto='.2s',
        labels={'ProductCategory': 'Category', 'Total_Revenue': 'Revenue (NPR)'}
    )
    st.plotly_chart(fig_cat, use_container_width=True)
    p1, p2 = st.columns(2)
    with p1:
        st.subheader("Top 10 Products by Revenue")
        top_prod_rev = df_filtered.groupby('ProductName')['TotalAmount'].sum().reset_index().sort_values(by='TotalAmount', ascending=False).head(10)
        st.dataframe(top_prod_rev.style.format({'TotalAmount': 'NPR {:,.2f}'}), use_container_width=True)

    with p2:
        st.subheader("Top 10 Products by Quantity Sold")
        top_prod_qty = df_filtered.groupby('ProductName')['Quantity'].sum().reset_index().sort_values(by='Quantity', ascending=False).head(10)
        st.dataframe(top_prod_qty, use_container_width=True)

with tab4:
    col_p1, col_p2 = st.columns(2)
    with col_p1:
        st.subheader("Payment Method Usage Share")
        pay_dist = df_filtered['PaymentMethod'].value_counts().reset_index()
        pay_dist.columns = ['PaymentMethod', 'Count']
        fig_pay = px.pie(
            pay_dist, 
            names='PaymentMethod', 
            values='Count',
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        st.plotly_chart(fig_pay, use_container_width=True)
    with col_p2:
        st.subheader("Avg Transaction Value by Payment Method")
        pay_avg = df_filtered.groupby('PaymentMethod')['TotalAmount'].mean().reset_index().sort_values(by='TotalAmount', ascending=False)
        fig_pay_avg = px.bar(
            pay_avg, 
            x='PaymentMethod', 
            y='TotalAmount',
            color='PaymentMethod',
            text_auto='.2f',
            labels={'TotalAmount': 'Avg Amount (NPR)'}
        )
        st.plotly_chart(fig_pay_avg, use_container_width=True)

with tab5:
    st.subheader("🤖 Transaction Value Simulator")
    st.write("Estimate transaction values for stock planning or customer checkout simulations.")
    @st.cache_resource
    def train_model(data):
        X = data[['Quantity', 'UnitPrice', 'Branch', 'ProductCategory']].copy()
        X = pd.get_dummies(X, columns=['Branch', 'ProductCategory'], drop_first=True)
        y = data['TotalAmount']
        rf = RandomForestRegressor(n_estimators=50, random_state=42)
        rf.fit(X, y)
        return rf, X.columns
    model, feature_cols = train_model(df)
    col_sim1, col_sim2 = st.columns(2)
    with col_sim1:
        sim_category = st.selectbox("Product Category", sorted(list(df['ProductCategory'].unique())))
        sim_branch = st.selectbox("Store Branch", sorted(list(df['Branch'].unique())))
        sim_qty = st.slider("Quantity Selected", min_value=1, max_value=10, value=2)
        sim_unit_price = st.number_input("Unit Price (NPR)", min_value=10.0, max_value=5000.0, value=250.0, step=10.0)
    with col_sim2:
        st.markdown("#### **Prediction Summary**")
        input_data = pd.DataFrame(0, index=[0], columns=feature_cols)
        input_data['Quantity'] = sim_qty
        input_data['UnitPrice'] = sim_unit_price
        branch_col = f"Branch_{sim_branch}"
        cat_col = f"ProductCategory_{sim_category}"
        if branch_col in input_data.columns:
            input_data[branch_col] = 1
        if cat_col in input_data.columns:
            input_data[cat_col] = 1
        predicted_val = model.predict(input_data)[0]
        st.metric("Estimated Total Amount", f"NPR {predicted_val:,.2f}")
        st.info(f"Formula Verification: {sim_qty} × NPR {sim_unit_price:,.2f} = NPR {sim_qty * sim_unit_price:,.2f}")

st.markdown("---")
st.caption("Bhatbhateni Superstore Analytics Dashboard | Developed for Data Portfolio & Portfolio Showcase")