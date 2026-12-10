
from fastapi import FastAPI, HTTPException, Query
from pathlib import Path
import pandas as pd

# Project configuration
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "processed"

app = FastAPI(
    title="Automotive Market Intelligence API",
    description=(
        "REST API for automotive market analysis, "
        "vehicle demand forecasting and business intelligence."
    ),
    version="1.1.0"
)


# Data loading utility
def load_data(filename):

    path = DATA_DIR / filename

    if not path.exists():
        raise HTTPException(
            status_code=404,
            detail=f"Dataset not found: {filename}"
        )

    return pd.read_csv(path)


# Convert DataFrame to JSON-compatible records
def to_records(df):

    return df.astype(object).where(
        pd.notna(df), None
    ).to_dict(orient="records")


# Homepage
@app.get("/", tags=["System"])
def home():

    return {
        "project": "Automotive Market Intelligence",
        "developer": "Mearg Belay Brhane",
        "version": "1.1.0",
        "status": "running"
    }


# Health check
@app.get("/health", tags=["System"])
def health_check():

    required_files = [
        "manufacturer_clean.csv",
        "vehicle_model_clean.csv",
        "monthly_sales_clean.csv",
        "data_quality_report.csv"
    ]

    missing_files = [
        name for name in required_files
        if not (DATA_DIR / name).exists()
    ]

    if missing_files:
        raise HTTPException(
            status_code=503,
            detail={
                "status": "unhealthy",
                "missing_files": missing_files
            }
        )

    return {
        "status": "healthy",
        "data_available": True
    }


# Market overview
@app.get("/market/overview", tags=["Market Intelligence"])
def market_overview():

    monthly = load_data("monthly_sales_clean.csv")
    manufacturers = load_data("manufacturer_clean.csv")

    return {
        "country": "Norway",
        "start_date": str(monthly["date"].min()),
        "end_date": str(monthly["date"].max()),
        "total_vehicle_sales": int(monthly["quantity"].sum()),
        "monthly_observations": int(len(monthly)),
        "average_monthly_sales": round(
            float(monthly["quantity"].mean()), 2
        ),
        "manufacturer_categories": int(
            manufacturers["make"].nunique()
        )
    }


# Historical monthly sales
@app.get("/market/monthly", tags=["Market Intelligence"])
def monthly_sales(
    start_year: int = Query(2007, ge=2007, le=2017),
    end_year: int = Query(2017, ge=2007, le=2017)
):

    if start_year > end_year:
        raise HTTPException(
            status_code=400,
            detail="Start year must not exceed end year."
        )

    df = load_data("monthly_sales_clean.csv")

    df = df[
        df["year"].between(start_year, end_year)
    ].sort_values("date")

    return {
        "records": len(df),
        "data": to_records(df)
    }


# Manufacturer rankings
@app.get("/manufacturers/top", tags=["Manufacturer Intelligence"])
def top_manufacturers(
    limit: int = Query(10, ge=1, le=100),
    start_year: int = Query(2007, ge=2007, le=2017),
    end_year: int = Query(2016, ge=2007, le=2017)
):

    if start_year > end_year:
        raise HTTPException(
            status_code=400,
            detail="Invalid year range."
        )

    df = load_data("manufacturer_clean.csv")

    df = df[
        df["year"].between(start_year, end_year)
    ]

    ranking = (
        df.groupby("make", as_index=False)["quantity"]
        .sum()
        .sort_values("quantity", ascending=False)
        .head(limit)
    )

    ranking = ranking.rename(
        columns={"quantity": "total_sales"}
    )

    return {
        "start_year": start_year,
        "end_year": end_year,
        "manufacturers": to_records(ranking)
    }


# Electric vehicle trends
@app.get("/ev/trends", tags=["Electric Vehicles"])
def electric_vehicle_trends():

    df = load_data("monthly_sales_clean.csv")

    df = df.dropna(
        subset=["quantity_electric"]
    ).copy()

    df = df[df["quantity"] > 0]

    df["electric_market_share"] = (
        df["quantity_electric"] /
        df["quantity"] * 100
    ).round(2)

    columns = [
        "date",
        "year",
        "month",
        "quantity",
        "quantity_electric",
        "electric_market_share",
        "avg_co2"
    ]

    return {
        "records": len(df),
        "data": to_records(df[columns])
    }


# Data quality report
@app.get("/data-quality", tags=["Data Quality"])
def data_quality():

    df = load_data("data_quality_report.csv")

    return {
        "variables": len(df),
        "report": to_records(df)
    }
# ============================================================
# DEMAND FORECASTING ENDPOINTS
# ============================================================


# Future vehicle demand forecasts
@app.get("/forecast/future", tags=["Demand Forecasting"])
def future_forecast():

    df = load_data("future_forecasts.csv")

    return {
        "country": "Norway",
        "forecast_horizon_months": len(df),
        "data": to_records(df)
    }


# Forecasting model performance comparison
@app.get("/forecast/comparison", tags=["Demand Forecasting"])
def forecast_comparison():

    df = load_data("model_comparison.csv")

    return {
        "records": len(df),
        "models": to_records(df)
    }


# Time-series cross-validation results
@app.get("/forecast/validation", tags=["Demand Forecasting"])
def forecast_validation():

    df = load_data("cross_validation_results.csv")

    return {
        "records": len(df),
        "results": to_records(df)
    }


# Cross-validation performance summary
@app.get(
    "/forecast/validation/summary",
    tags=["Demand Forecasting"]
)
def forecast_validation_summary():

    df = load_data("cross_validation_summary.csv")

    return {
        "records": len(df),
        "summary": to_records(df)
    }


# Random Forest feature importance
@app.get(
    "/forecast/feature-importance",
    tags=["Demand Forecasting"]
)
def forecast_feature_importance():

    df = load_data("feature_importance.csv")

    return {
        "model": "Random Forest",
        "records": len(df),
        "features": to_records(df)
    }


# Business forecasting KPIs
@app.get(
    "/forecast/business-kpis",
    tags=["Demand Forecasting"]
)
def forecast_business_kpis():

    df = load_data("business_forecast_kpis.csv")

    return {
        "country": "Norway",
        "records": len(df),
        "business_kpis": to_records(df)
    }


# Forecasting model selection report
@app.get(
    "/forecast/model-selection",
    tags=["Demand Forecasting"]
)
def forecast_model_selection():

    df = load_data("model_selection_report.csv")

    return {
        "records": len(df),
        "report": to_records(df)
    }