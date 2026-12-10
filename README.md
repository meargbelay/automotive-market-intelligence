# Automotive Market Intelligence & Demand Forecasting

An end-to-end automotive data analytics and machine learning project designed to support market intelligence, vehicle demand forecasting, and data-driven business decisions.

## Project Overview

This project analyzes historical Norwegian automotive market data from January 2007 to January 2017.

The platform integrates data engineering, SQL analytics, statistical modeling, machine learning, interactive visualization, and REST API development.

## Business Objectives

- Analyze automotive market trends and historical sales performance.
- Evaluate manufacturer performance and market share.
- Investigate electric vehicle adoption.
- Forecast future vehicle demand.
- Compare statistical and machine learning forecasting models.
- Support data-driven automotive business decisions.

## Dataset Overview

| Metric | Value |
|---|---:|
| Country | Norway |
| Historical vehicle sales | 1,347,250 |
| Monthly observations | 121 |
| Manufacturer categories | 66 |
| Average monthly sales | 11,134 |
| Missing months | 0 |

## Technical Architecture

Historical Automotive Data
    -> Data Cleaning and Validation
    -> Exploratory Data Analysis
    -> SQL Analytics
    -> Feature Engineering
    -> Machine Learning and Forecasting
    -> Streamlit Dashboard and FastAPI

## Machine Learning and Forecasting

Three forecasting approaches were developed and evaluated:

- Seasonal Naive Baseline
- SARIMA
- Random Forest Regressor

### Holdout Test Performance

| Model | MAE | RMSE | MAPE |
|---|---:|---:|---:|
| SARIMA | 798.82 | 957.93 | 6.28% |
| Random Forest | 866.37 | 976.29 | 6.57% |
| Seasonal Naive | 1030.92 | 1153.03 | 8.04% |

SARIMA achieved a 21.86% reduction in MAPE compared with the seasonal naive baseline.

### Time-Series Cross-Validation

| Model | Mean MAE | Mean RMSE | Mean MAPE |
|---|---:|---:|---:|
| Random Forest | 739.84 | 944.69 | 5.86% |
| SARIMA | 792.76 | 1007.35 | 6.44% |
| Seasonal Naive | 848.39 | 1185.04 | 6.85% |

Random Forest achieved the lowest average cross-validation error, while SARIMA demonstrated the strongest holdout performance and more stable cross-validation MAPE.

## Interactive Dashboard

The Streamlit dashboard contains five analytical modules:

1. Market Overview
2. Manufacturer Intelligence
3. Electric Vehicle Analysis
4. Demand Forecasting
5. Data Quality

## REST API

The FastAPI backend provides 14 endpoints covering:

- System health monitoring
- Automotive market overview
- Monthly vehicle sales
- Manufacturer rankings
- Electric vehicle trends
- Data quality reporting
- Historical demand forecasts
- Model performance comparison
- Cross-validation results
- Feature importance
- Business forecasting KPIs
- Model selection

The API serves precomputed forecasting results.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Database Analytics | SQL |
| Machine Learning | Scikit-learn |
| Statistical Modeling | Statsmodels |
| Visualization | Matplotlib, Seaborn, Altair |
| Dashboard | Streamlit |
| Backend | FastAPI, Uvicorn |
| Development | Jupyter Notebook, Git, GitHub |

## Project Structure

- api/ - FastAPI backend
- dashboard/ - Streamlit application
- models/ - Trained forecasting models
- 01_exploratory_data_analysis.ipynb
- 02_sql_database_and_analytics.ipynb
- 03_vehicle_demand_forecasting.ipynb
- requirements.txt - Python dependencies

## Installation

Clone the repository and install the dependencies:

    git clone https://github.com/meargbelay/automotive-market-intelligence.git
    cd automotive-market-intelligence
    python -m venv .venv
    python -m pip install -r requirements.txt

Use the virtual environment Python interpreter when installing dependencies and running the applications.

## Run the Dashboard

    python -m streamlit run dashboard/app.py

Open http://localhost:8501

## Run the REST API

    python -m uvicorn api.main:app --reload

API documentation: http://127.0.0.1:8000/docs

## Data Availability and Limitations

Raw and processed datasets are currently excluded from the public repository pending a review of redistribution permissions.

The dashboard and API require the corresponding processed datasets to run.

The forecasts cover February 2017 to January 2018 and demonstrate historical forecasting methodology rather than current automotive market predictions.

Vehicle model-level records provide partial market coverage.

## Future Improvements

- Automated data ingestion pipelines
- Live automotive market data integration
- Docker containerization
- Automated testing and CI/CD
- Cloud deployment
- Model monitoring and retraining

## Author

**Mearg Belay Brhane**

MSc Bioinformatics | Data Analytics | Machine Learning | Data Engineering

GitHub: https://github.com/meargbelay

Email: meargbelay59@gmail.com

## Project Purpose

This project was developed as a professional portfolio demonstrating practical skills in automotive analytics, data engineering, machine learning, business intelligence, and software development.

## Dashboard Preview

### Market Overview
![Market Overview](screenshots/market_overview.png)

### Manufacturer Intelligence
![Manufacturer Intelligence](screenshots/manufacturer_intelligence.png)

### Electric Vehicle Analysis
![Electric Vehicle Analysis](screenshots/electric_vehicle_analysis.png)

### Demand Forecasting
![Demand Forecasting](screenshots/demand_forecasting.png)

### Data Quality
![Data Quality](screenshots/data_quality.png)

### FastAPI Documentation
![API Documentation](screenshots/api_documentation.png)


