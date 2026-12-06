# Olist — E-Commerce Intelligence & Exploratory Data Analysis

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-purple)
![NumPy](https://img.shields.io/badge/NumPy-Numerical%20Computing-blue)
![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Visualization-green)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange)

## Overview

An end-to-end Exploratory Data Analysis (EDA) project designed to uncover actionable business insights from the Brazilian e-commerce marketplace Olist.

The project analyses approximately 100,000 historical customer orders across multiple interconnected datasets to understand sales performance, customer satisfaction, delivery efficiency, purchasing behaviour and operational challenges.

By combining statistical analysis, feature engineering, relational data integration and interactive visualisations, this project demonstrates how raw transactional data can be transformed into meaningful business intelligence.

## Problem Statement

E-commerce marketplaces generate large volumes of transactional and operational data. However, without systematic analysis, businesses struggle to identify delivery bottlenecks, understand customer dissatisfaction and evaluate marketplace performance.

This project explores the relationships between logistics, sales, payment behaviour and customer reviews to support evidence-based business decisions.

## Business Objectives

- Identify factors associated with customer satisfaction.
- Analyse the relationship between delivery delays and customer reviews.
- Evaluate sales performance across product categories.
- Identify geographical differences in marketplace performance.
- Understand customer payment preferences and purchasing behaviour.
- Analyse monthly sales trends and seasonal patterns.
- Identify anomalies, inconsistencies and data-quality issues.

## Dataset

**Brazilian E-Commerce Public Dataset by Olist**

- Source: [Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- Domain: E-Commerce and Retail
- Records: Approximately 100,000 orders
- Period: 2016–2018
- Format: CSV
- Related tables: 9

The dataset is downloaded automatically from Kaggle during notebook execution.

| Dataset | Description |
|---|---|
| Orders | Order status and delivery timestamps |
| Customers | Anonymised customer information |
| Order Items | Product prices and freight charges |
| Payments | Payment methods and transaction values |
| Reviews | Customer ratings and feedback |
| Products | Product attributes and categories |
| Sellers | Seller information and location |
| Geolocation | Geographical information |
| Category Translation | English product category names |

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| NumPy | Numerical computing and vectorisation |
| Pandas | Data manipulation and integration |
| Matplotlib | Customised static visualisations |
| Seaborn | Statistical visualisations |
| Plotly Express | Interactive data visualisations |
| OpenPyXL | Excel file operations |
| Jupyter Notebook | Reproducible analysis and documentation |

## Project Architecture

```text
              Kaggle Dataset URL
                      |
              Automatic Download
                      |
               Raw Data Storage
                      |
          Data Inspection & Validation
                      |
               Data Preprocessing
                      |
               Feature Engineering
                      |
             Multi-Table Integration
                      |
              Statistical Analysis
                      |
          Exploratory Data Analysis
                      |
        Static & Interactive Visualisations
                      |
         Business Insights & Recommendations
```

## Core Features

### 1. Automated Data Acquisition

- Direct dataset download from Kaggle.
- Automatic ZIP extraction.
- CSV loading using Pandas.
- Preservation of original raw data.
- Reproducible data-loading pipeline.

### 2. Data Preprocessing

- Missing-value detection and treatment.
- Duplicate identification and removal.
- Data-type conversion.
- Date and timestamp processing.
- String cleaning and category standardisation.
- Data-quality assessment.

### 3. Feature Engineering

The analysis derives business-oriented features from existing transactional data, including:

- Actual delivery duration.
- Estimated delivery duration.
- Delivery delay.
- Late delivery indicators.
- Order value.
- Freight charges.
- Purchase month and year.
- Delivery performance categories.

### 4. Relational Data Integration

Multiple relational tables are integrated using meaningful primary and foreign keys.

The integration process includes:

- Inner, left, right and outer joins.
- Primary and foreign key validation.
- Duplicate key investigation.
- Matched and unmatched record analysis.
- Pre-merge and post-merge row-count validation.
- Child-table aggregation to prevent double-counting.

### 5. Statistical Analysis

- Mean, median and mode.
- Variance and standard deviation.
- Percentiles and quartiles.
- Skewness and kurtosis.
- Empirical rule.
- Central Limit Theorem.
- Covariance analysis.
- Pearson and Spearman correlation.
- IQR and Z-score outlier detection.
- Outlier removal, capping and retention comparisons.

### 6. Data Visualisation

The project combines static statistical charts with interactive visualisations.

| Visualisation | Analytical Purpose |
|---|---|
| Histogram and KDE | Distribution analysis |
| Box plot | Spread and outlier detection |
| Bar chart | Category comparisons |
| Line chart | Monthly sales trends |
| Scatter plot | Numerical relationships |
| Correlation heatmap | Feature relationships |
| Pairplot | Multivariate analysis |
| Sampling distribution | Central Limit Theorem |
| Plotly charts | Interactive business exploration |

## Project Structure

```text
Olist_EDA_Project/
│
├── Olist_EDA.ipynb
├── eda_utils.py
├── requirements.txt
├── README.md
│
├── data/                 # Generated during execution
└── outputs/              # Generated analysis outputs
```

| File | Description |
|---|---|
| `Olist_EDA.ipynb` | Complete documented exploratory data analysis |
| `eda_utils.py` | Reusable data-analysis helper functions |
| `requirements.txt` | Required Python dependencies |
| `README.md` | Project documentation |
| `data/` | Downloaded dataset files |
| `outputs/` | Generated charts and supporting outputs |

## Installation and Setup

### Step 1 — Clone the repository

```bash
git clone <repository-url>
cd Olist_EDA_Project
```

Alternatively, download and extract the repository ZIP file.

### Step 2 — Create a virtual environment

```bash
python -m venv venv
```

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### Step 3 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Launch Jupyter Notebook

```bash
jupyter notebook
```

Open `Olist_EDA.ipynb` and execute all cells sequentially.

An internet connection is required for the initial dataset download. Kaggle authentication may be required depending on dataset access conditions.

## Academic Coverage

This project is developed as part of the CSB314 — Exploratory Data Analysis major assessment.

| Unit | Topics Covered |
|---|---|
| Unit I | EDA mindset, workflow and documentation |
| Unit II | NumPy and numerical computing |
| Unit III | Pandas, inspection and data cleaning |
| Unit IV | Feature engineering and data integration |
| Unit V | Descriptive statistics, correlation and data quality |
| Unit VI | Visualisation and communication of insights |

The notebook is structured around all 23 prescribed assessment tasks.

## Reproducibility

The project follows reproducible analytical practices:

- Fixed random seed of 42.
- Relative file paths.
- Separate raw and processed data.
- Reusable helper functions.
- Documented dependencies.
- Programmatically generated statistics and visualisations.
- Validated relational data integration.

## Business Applications

The analytical framework can support:

- E-commerce marketplace analytics.
- Supply chain optimisation.
- Logistics performance monitoring.
- Customer experience management.
- Product category performance analysis.
- Business intelligence reporting.
- Data-driven operational planning.

## Ethics and Limitations

- The dataset contains anonymised customer identifiers.
- Individual customer re-identification is not attempted.
- Historical marketplace data may not represent current consumer behaviour.
- Missing values and incomplete records can influence analytical conclusions.
- Statistical correlation does not establish causation.
- Dataset usage must comply with the licence and terms published on Kaggle.

## Future Enhancements

- Machine learning-based delivery delay prediction.
- Customer satisfaction prediction.
- Customer segmentation using clustering.
- Time-series sales forecasting.
- NLP-based customer review sentiment analysis.
- Interactive business intelligence dashboard.
- Automated data-quality monitoring.

## Project Status

The analytical implementation is prepared. Full dataset execution, output verification and final interpretation must be completed before academic submission.

## Author

**A Ramcharan**

B.Tech — Computer Science and Engineering (Generative AI)  
Lovely Professional University

- [GitHub](https://github.com/Ramcharan0600)
- [LinkedIn](https://www.linkedin.com/in/a-ramcharan/)

## Acknowledgements

- Olist for providing the Brazilian E-Commerce Public Dataset.
- Kaggle for hosting the dataset.
- The open-source Python data science community.

---

**Transforming raw e-commerce data into actionable business intelligence through statistical exploration and data visualisation.**