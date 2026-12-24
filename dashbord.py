import streamlit as st
import pandas as pd
import openpyxl
import plotly.express as px
import statistics

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Weekly Sales Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. PROFESSIONAL CSS
# ==========================================

st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #f4f7fc;
}

/* Main Container Spacing */
.block-container {
    padding: 2rem 2.5rem 3rem 2.5rem;
    max-width: 1600px;
}

/* Main Heading */
.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #172554;
    margin-bottom: 5px;
}

.subtitle {
    color: #64748b;
    font-size: 15px;
    margin-bottom: 25px;
}

/* Section Headings */
.section-heading {
    color: #172554;
    font-size: 23px;
    font-weight: 750;
    margin-top: 15px;
    margin-bottom: 18px;
}

/* KPI Cards */
.kpi-card {
    padding: 24px 18px;
    border-radius: 16px;
    color: white;
    text-align: left;
    min-height: 135px;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.10);
    transition: all 0.3s ease;
    margin-bottom: 12px;
}

.kpi-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 25px rgba(15, 23, 42, 0.20);
}

.kpi-title {
    font-size: 15px;
    font-weight: 600;
    margin-bottom: 15px;
    opacity: 0.95;
}

.kpi-value {
    font-size: 27px;
    font-weight: 800;
    letter-spacing: 0.3px;
}

/* KPI Gradients */
.kpi-1 {
    background: linear-gradient(135deg, #2563eb, #6366f1);
}

.kpi-2 {
    background: linear-gradient(135deg, #059669, #10b981);
}

.kpi-3 {
    background: linear-gradient(135deg, #ea580c, #fbbf24);
}

.kpi-4 {
    background: linear-gradient(135deg, #9333ea, #6366f1);
}

/* Dashboard Information Cards */
.info-card {
    background: white;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #e2e8f0;
    box-shadow: 0 3px 12px rgba(15, 23, 42, 0.04);
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #172554;
}

[data-testid="stSidebar"] * {
    color: white;
}

/* Buttons */
.stButton button {
    border-radius: 9px;
    font-weight: 600;
}

/* DataFrame */
[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
}

/* Divider */
hr {
    margin-top: 25px;
    margin-bottom: 25px;
    border-color: #dbe3ef;
}

/* Footer */
.footer {
    text-align: center;
    color: #64748b;
    padding: 20px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. READ EXCEL DATA
# ==========================================

df = pd.read_excel(
    "weekly_report.xlsx",
    engine="openpyxl",
    sheet_name="weekly_report"
)

# Validate required columns
required_columns = ["Id", "Product", "Price", "Revenue"]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    st.error(f"Missing Excel columns: {missing_columns}")
    st.stop()

# Convert numeric columns
df["Revenue"] = pd.to_numeric(
    df["Revenue"], errors="coerce"
)

df["Price"] = pd.to_numeric(
    df["Price"], errors="coerce"
)

df = df.dropna(subset=["Revenue"])


# ==========================================
# 4. CALCULATE STATISTICS
# ==========================================

total_sum = df["Revenue"].sum()
max_sale = df["Revenue"].max()
min_sale = df["Revenue"].min()
average_sale = df["Revenue"].mean()
median_sale = statistics.median(df["Revenue"])
total_products = df["Id"].count()
total_expense = df["Price"].sum()

# Mode
mode_sale = statistics.mode(df["Revenue"]) if not df.empty else 0


# ==========================================
# 5. SIDEBAR
# ==========================================

st.sidebar.title("📊 SALES ANALYTICS")
st.sidebar.caption("Weekly Business Intelligence")
st.sidebar.divider()

st.sidebar.subheader("Dashboard Navigation")

page = st.sidebar.radio(
    "Select Section",
    [
        "Dashboard",
        "Sales Report",
        "Statistical Analysis"
    ]
)

st.sidebar.divider()

st.sidebar.subheader("Product Filter")

products = ["All Products"] + sorted(
    df["Product"].dropna().astype(str).unique().tolist()
)

selected_product = st.sidebar.selectbox(
    "Choose Product",
    products
)

if selected_product != "All Products":
    filtered_df = df[
        df["Product"].astype(str) == selected_product
    ]
else:
    filtered_df = df.copy()


# Filtered calculations
revenue = filtered_df["Revenue"].sum()
maximum = filtered_df["Revenue"].max()
average = filtered_df["Revenue"].mean()
product_count = filtered_df["Id"].count()
expense = filtered_df["Price"].sum()


# ==========================================
# 6. DASHBOARD HEADER
# ==========================================

st.markdown(
    '<div class="main-title">📊 Weekly Sales Analytics Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Monitor your business performance, '
    'revenue growth, product sales and financial statistics.</div>',
    unsafe_allow_html=True
)

st.caption(f"Currently viewing: {selected_product}")


# ==========================================
# 7. DASHBOARD PAGE
# ==========================================

if page == "Dashboard":

    st.markdown(
        '<div class="section-heading">📌 Business Overview</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4, gap="medium")

    # KPI 1
    with col1:
        st.markdown(f"""
        <div class="kpi-card kpi-1">
            <div class="kpi-title">💰 Total Revenue</div>
            <div class="kpi-value">₹ {revenue:,.2f}</div>
        </div>
        """, unsafe_allow_html=True)

    # KPI 2
    with col2:
        st.markdown(f"""
        <div class="kpi-card kpi-2">
            <div class="kpi-title">📈 Maximum Sale</div>
            <div class="kpi-value">₹ {maximum:,.2f}</div>
        </div>
        """, unsafe_allow_html=True)

    # KPI 3
    with col3:
        st.markdown(f"""
        <div class="kpi-card kpi-3">
            <div class="kpi-title">📊 Average Sale</div>
            <div class="kpi-value">₹ {average:,.2f}</div>
        </div>
        """, unsafe_allow_html=True)

    # KPI 4
    with col4:
        st.markdown(f"""
        <div class="kpi-card kpi-4">
            <div class="kpi-title">📦 Total Products</div>
            <div class="kpi-value">{product_count}</div>
        </div>
        """, unsafe_allow_html=True)


    # Revenue Summary
    st.divider()

    st.markdown(
        '<div class="section-heading">💹 Revenue Summary</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3 = st.columns(3, gap="medium")

    with c1:
        st.metric(
            "Total Revenue",
            f"₹ {revenue:,.2f}"
        )

    with c2:
        st.metric(
            "Total Expense / Price",
            f"₹ {expense:,.2f}"
        )

    with c3:
        st.metric(
            "Net Difference",
            f"₹ {revenue - expense:,.2f}"
        )


    # Charts
    st.divider()

    st.markdown(
        '<div class="section-heading">📈 Sales Visualization</div>',
        unsafe_allow_html=True
    )

    chart1, chart2 = st.columns(2, gap="large")

    with chart1:

        pie_fig = px.pie(
            filtered_df,
            names="Product",
            values="Revenue",
            hole=0.55,
            title="Product-wise Revenue Distribution",
            color_discrete_sequence=px.colors.qualitative.Set2
        )

        pie_fig.update_traces(
            textposition="inside",
            textinfo="percent+label",
            hole=0.55
        )

        pie_fig.update_layout(
            template="plotly_white",
            height=420,
            margin=dict(t=60, b=20, l=20, r=20),
            legend_title="Products"
        )

        st.plotly_chart(
            pie_fig,
            use_container_width=True
        )

    with chart2:

        bar_fig = px.bar(
            filtered_df,
            x="Product",
            y="Revenue",
            title="Product-wise Revenue Comparison",
            text_auto=".2s",
            color="Product",
            color_discrete_sequence=px.colors.qualitative.Pastel
        )

        bar_fig.update_layout(
            template="plotly_white",
            height=420,
            showlegend=False,
            xaxis_title="Product",
            yaxis_title="Revenue (₹)",
            margin=dict(t=60, b=20, l=20, r=20)
        )

        st.plotly_chart(
            bar_fig,
            use_container_width=True
        )


# ==========================================
# 8. SALES REPORT PAGE
# ==========================================

elif page == "Sales Report":

    st.markdown(
        '<div class="section-heading">📃 Weekly Sales Report</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Detailed product-wise weekly sales records."
    )

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    # Download report
    excel_data = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇ Download Sales Report CSV",
        data=excel_data,
        file_name="weekly_sales_report.csv",
        mime="text/csv"
    )


# ==========================================
# 9. STATISTICAL ANALYSIS PAGE
# ==========================================

elif page == "Statistical Analysis":

    st.markdown(
        '<div class="section-heading">📊 Statistical Analysis</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Statistical calculations based on the selected sales data."
    )

    if filtered_df.empty:
        st.warning("No sales records available.")
    else:

        statistical_data = {
            "Statistical Calculation": [
                "Total Revenue",
                "Total Expense / Price",
                "Maximum Sale",
                "Minimum Sale",
                "Average / Mean",
                "Median",
                "Mode",
                "Total Product Records"
            ],

            "Result": [
                f"₹ {revenue:,.2f}",
                f"₹ {expense:,.2f}",
                f"₹ {maximum:,.2f}",
                f"₹ {filtered_df['Revenue'].min():,.2f}",
                f"₹ {average:,.2f}",
                f"₹ {statistics.median(filtered_df['Revenue']):,.2f}",
                f"₹ {statistics.mode(filtered_df['Revenue']):,.2f}",
                product_count
            ]
        }

        stats_df = pd.DataFrame(statistical_data)

        st.dataframe(
            stats_df,
            use_container_width=True,
            hide_index=True
        )


# ==========================================
# 10. FOOTER
# ==========================================

st.divider()

st.markdown("""
<div class="footer">
    📊 Weekly Sales Analytics Dashboard |
    Developed with Python, Streamlit, Pandas & Plotly 🚀
</div>
""", unsafe_allow_html=True)