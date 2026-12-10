
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# --------------------------------------------------
# 1. Application configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Automotive Market Intelligence",
    page_icon="🚗",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "processed"


# --------------------------------------------------
# 2. Load datasets
# --------------------------------------------------

@st.cache_data
def load_data():

    monthly = pd.read_csv(
        DATA_DIR / "monthly_sales_clean.csv",
        parse_dates=["date"]
    )

    manufacturer = pd.read_csv(
        DATA_DIR / "manufacturer_clean.csv",
        parse_dates=["date"]
    )

    models = pd.read_csv(
        DATA_DIR / "vehicle_model_clean.csv",
        parse_dates=["date"]
    )

    comparison = pd.read_csv(
        DATA_DIR / "model_comparison.csv"
    )

    forecasts = pd.read_csv(
        DATA_DIR / "future_forecasts.csv",
        parse_dates=["date"]
    )

    business = pd.read_csv(
        DATA_DIR / "business_forecast_kpis.csv"
    )

    validation = pd.read_csv(
        DATA_DIR / "cross_validation_summary.csv"
    )

    test_forecasts = pd.read_csv(
        DATA_DIR / "forecast_comparison.csv",
        parse_dates=["date"]
    )

    quality = pd.read_csv(
        DATA_DIR / "data_quality_report.csv"
    )

    return (
        monthly,
        manufacturer,
        models,
        comparison,
        forecasts,
        business,
        validation,
        test_forecasts,
        quality
    )


try:

    (
        monthly,
        manufacturer,
        models,
        comparison,
        forecasts,
        business,
        validation,
        test_forecasts,
        quality
    ) = load_data()

except Exception as error:

    st.error(f"Unable to load project data: {error}")
    st.stop()


# --------------------------------------------------
# 3. Sidebar navigation
# --------------------------------------------------

st.sidebar.title("Automotive Intelligence")

page = st.sidebar.radio(
    "Navigation",
    [
        "Market Overview",
        "Manufacturer Intelligence",
        "Electric Vehicle Analysis",
        "Demand Forecasting",
        "Data Quality"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "Historical Norwegian automotive data: "
    "January 2007 – January 2017."
)

st.sidebar.caption(
    "Developed by Mearg Belay Brhane"
)


# --------------------------------------------------
# 4. Market overview
# --------------------------------------------------

if page == "Market Overview":

    st.title("Automotive Market Intelligence")

    st.caption(
        "Historical vehicle sales and "
        "market performance in Norway"
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Vehicle Sales",
        f"{monthly['quantity'].sum():,.0f}"
    )

    col2.metric(
        "Monthly Observations",
        len(monthly)
    )

    col3.metric(
        "Average Monthly Sales",
        f"{monthly['quantity'].mean():,.0f}"
    )

    col4.metric(
        "Manufacturers",
        manufacturer["make"].nunique()
    )

    st.subheader("Monthly Vehicle Sales")

    fig = px.line(
        monthly.sort_values("date"),
        x="date",
        y="quantity",
        labels={
            "date": "Date",
            "quantity": "Vehicles Sold"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Annual Vehicle Sales")

    # Exclude incomplete year 2017
    annual = (
        monthly[monthly["year"] < 2017]
        .groupby("year", as_index=False)["quantity"]
        .sum()
    )

    fig = px.bar(
        annual,
        x="year",
        y="quantity",
        labels={
            "year": "Year",
            "quantity": "Vehicles Sold"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Annual Market Growth")

    annual["growth_pct"] = (
        annual["quantity"].pct_change() * 100
    )

    fig = px.bar(
        annual,
        x="year",
        y="growth_pct",
        labels={
            "growth_pct": "Annual Growth (%)",
            "year": "Year"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# --------------------------------------------------
# 5. Manufacturer intelligence
# --------------------------------------------------

elif page == "Manufacturer Intelligence":

    st.title("Manufacturer Intelligence")

    years = sorted(
        manufacturer["year"].unique()
    )

    selected_years = st.slider(
        "Select year range",
        min_value=int(min(years)),
        max_value=int(max(years)),
        value=(int(min(years)), 2016)
    )

    filtered = manufacturer[
        manufacturer["year"].between(
            selected_years[0],
            selected_years[1]
        )
    ]

    top_n = st.slider(
        "Number of manufacturers",
        min_value=5,
        max_value=20,
        value=10
    )

    brand_sales = (
        filtered.groupby("make", as_index=False)
        ["quantity"]
        .sum()
        .sort_values("quantity", ascending=False)
    )

    brand_sales["market_share"] = (
        brand_sales["quantity"]
        / filtered["quantity"].sum()
        * 100
    )

    top_brands = brand_sales.head(top_n)

    st.subheader("Leading Automotive Manufacturers")

    fig = px.bar(
        top_brands.sort_values("quantity"),
        x="quantity",
        y="make",
        orientation="h",
        labels={
            "quantity": "Vehicles Sold",
            "make": "Manufacturer"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Manufacturer Market Share")

    fig = px.bar(
        top_brands,
        x="make",
        y="market_share",
        labels={
            "make": "Manufacturer",
            "market_share": "Market Share (%)"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.dataframe(
        top_brands.round(2),
        use_container_width=True
    )

    st.subheader("Manufacturer Sales Trends")

    selected_brands = st.multiselect(
        "Select manufacturers",
        options=brand_sales["make"].tolist(),
        default=brand_sales["make"].head(3).tolist()
    )

    brand_trends = (
        filtered[
            filtered["make"].isin(selected_brands)
        ]
        .groupby(
            ["date", "make"],
            as_index=False
        )["quantity"]
        .sum()
        .sort_values("date")
    )

    fig = px.line(
        brand_trends,
        x="date",
        y="quantity",
        color="make"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    if selected_years[1] == 2017:
        st.warning(
            "2017 contains January data only."
        )


# --------------------------------------------------
# 6. Electric vehicle analysis
# --------------------------------------------------

elif page == "Electric Vehicle Analysis":

    st.title("Electric Vehicle Market Analysis")

    ev = monthly.dropna(
        subset=["quantity_electric"]
    ).copy()

    ev["ev_share"] = (
        ev["quantity_electric"]
        / ev["quantity"]
        * 100
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "Recorded Electric Vehicle Sales",
        f"{ev['quantity_electric'].sum():,.0f}"
    )

    col2.metric(
        "Latest Monthly EV Share",
        f"{ev.sort_values('date')['ev_share'].iloc[-1]:.2f}%"
    )

    st.subheader("Electric Vehicle Adoption")

    fig = px.line(
        ev.sort_values("date"),
        x="date",
        y="ev_share",
        labels={
            "date": "Date",
            "ev_share": "EV Market Share (%)"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Average Vehicle CO₂ Emissions")

    fig = px.line(
        monthly.sort_values("date"),
        x="date",
        y="avg_co2",
        labels={
            "date": "Date",
            "avg_co2": "Average CO₂ Emissions"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.info(
        "EV analysis includes only months with "
        "available electric vehicle observations. "
        "Missing historical values are not treated as zero."
    )


# --------------------------------------------------
# 7. Demand forecasting
# --------------------------------------------------

elif page == "Demand Forecasting":

    st.title("Vehicle Demand Forecasting")

    st.warning(
        "Historical forecasting demonstration: "
        "February 2017 – January 2018. "
        "These are not current market forecasts."
    )

    selected_model = st.selectbox(
        "Select forecasting model",
        ["Random Forest", "SARIMA", "Seasonal Naive"]
    )

    kpi = business[
        business["Model"] == selected_model
    ].iloc[0]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Forecast Total",
        f"{kpi['Forecast_Total']:,.0f}"
    )

    col2.metric(
        "Monthly Demand",
        f"{kpi['Average_Monthly_Demand']:,.0f}"
    )

    col3.metric(
        "Peak Demand",
        f"{kpi['Peak_Monthly_Demand']:,.0f}"
    )

    col4.metric(
        "Projected Growth",
        f"{kpi['Expected_Growth_Pct']:.2f}%"
    )

    st.subheader("Historical and Forecasted Demand")

    fig = go.Figure()

    recent = monthly.sort_values("date").tail(36)

    fig.add_trace(
        go.Scatter(
            x=recent["date"],
            y=recent["quantity"],
            name="Historical Sales",
            mode="lines"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=forecasts["date"],
            y=forecasts[selected_model],
            name=selected_model,
            mode="lines+markers",
            line=dict(dash="dash")
        )
    )

    if selected_model == "SARIMA":

        fig.add_trace(
            go.Scatter(
                x=forecasts["date"],
                y=forecasts["SARIMA_Upper_95"],
                mode="lines",
                line=dict(width=0),
                showlegend=False
            )
        )

        fig.add_trace(
            go.Scatter(
                x=forecasts["date"],
                y=forecasts["SARIMA_Lower_95"],
                mode="lines",
                fill="tonexty",
                line=dict(width=0),
                name="95% Forecast Interval"
            )
        )

    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Monthly Vehicle Sales",
        hovermode="x unified"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Final Test Performance")

    st.dataframe(
        comparison.round(2),
        use_container_width=True
    )

    fig = px.bar(
        comparison,
        x="Model",
        y="MAPE (%)",
        color="Model"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Cross-Validation Performance")

    st.dataframe(
        validation.round(2),
        use_container_width=True
    )

    st.subheader("Actual vs Predicted Sales")

    fig = px.line(
        test_forecasts,
        x="date",
        y=[
            "Actual",
            "Seasonal Naive",
            "SARIMA",
            "Random Forest"
        ]
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.download_button(
        label="Download Forecast Results",
        data=forecasts.to_csv(index=False),
        file_name="vehicle_demand_forecasts.csv",
        mime="text/csv"
    )


# --------------------------------------------------
# 8. Data quality
# --------------------------------------------------

elif page == "Data Quality":

    st.title("Data Quality and Reliability")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Manufacturer Records",
        len(manufacturer)
    )

    col2.metric(
        "Vehicle Model Records",
        len(models)
    )

    col3.metric(
        "Monthly Records",
        len(monthly)
    )

    st.subheader("Data Quality Report")

    st.dataframe(
        quality,
        use_container_width=True
    )

    missing = (
        monthly.isna().sum()
        .reset_index()
    )

    missing.columns = [
        "Variable",
        "Missing Records"
    ]

    fig = px.bar(
        missing,
        x="Variable",
        y="Missing Records"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.info(
        "Some variables were introduced later "
        "in the historical reporting period. "
        "Missing values should not automatically "
        "be interpreted as zero."
    )

    st.download_button(
        label="Download Data Quality Report",
        data=quality.to_csv(index=False),
        file_name="data_quality_report.csv",
        mime="text/csv"
    )
