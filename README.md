# 🏦 Banking Transaction & Fraud Analytics System

A complete **Data Analyst & Cyber-Fintech portfolio project** that uses **SQL, Python, Pandas, and SentinelBank AI (Interactive Web UI)** to analyze banking transactions, customer behavior, merchant activity, and real-time rule-based fraud patterns.

---

## 📌 Table of Contents
1. [Project Overview](#-project-overview)
2. [Key Analytical Features](#-key-analytical-features)
3. [System Architecture](#-system-architecture)
4. [Database Schema & ER Diagram](#-database-schema--er-diagram)
5. [Fraud Detection & Risk Scoring Engine](#-fraud-detection--risk-scoring-engine)
6. [SQL Analytics Suite (36 Queries & 6 Views)](#-sql-analytics-suite-36-queries--6-views)
7. [Python Data Cleaning & Quality Assurance](#-python-data-cleaning--quality-assurance)
8. [Interactive Streamlit Dashboard](#-interactive-streamlit-dashboard)
9. [Project Folder Structure](#-project-folder-structure)
10. [Installation & Execution Guide](#-installation--execution-guide)
11. [Business Questions Answered](#-business-questions-answered)
12. [Resume & Portfolio Description](#-resume--portfolio-description)

---

## 📖 Project Overview

Modern banking systems process millions of financial movements daily. Identifying suspicious anomalies, understanding customer value cohorts, monitoring channel failure rates, and assessing merchant exposures require a robust, data-driven analytical foundation.

This system provides an end-to-end data analytics workflow:
* **Relational Database**: 6 interconnected tables storing customers, accounts, cards, merchants, transactions, and fraud alerts.
* **Large-Scale Realistic Dataset**: Over **100,000 transactions**, **5,500 customers**, **7,500 accounts**, **8,500 cards**, **600 merchants**, and **10,000+ fraud alerts**.
* **36 Analytical SQL Queries**: Advanced queries using CTEs, Window Functions (`LAG()`, `LEAD()`, `RANK()`, `DENSE_RANK()`, `AVG() OVER()`), Subqueries, and Complex Joins.
* **Rule-Based Fraud Scoring**: 6-factor composite risk scoring (0–100 score) mapping to `LOW`, `MEDIUM`, `HIGH`, and `CRITICAL` risk tiers.
* **Interactive Streamlit Dashboard**: 5 analytical pages with dynamic multi-dimensional filters, real-time KPI metrics, Plotly visualizations, and automated dynamic business insights.

---

## 🌟 Key Analytical Features

### 1. Customer Analytics
* Lifetime transaction value (LTV / Total Spend) & transaction frequency.
* Dynamic customer segmentation cohorts (**VIP**, **High Value**, **Medium Value**, **Low Value**).
* Income vs. spending correlations and demographic distributions across occupations and cities.

### 2. Transaction Analytics
* Velocity tracking across channels (**Card**, **UPI**, **NetBanking**, **ATM**, **Bank Transfer**).
* Operational type breakdowns (**Payment**, **Debit**, **Transfer**, **Withdrawal**, **Credit**).
* Temporal flow analysis (daily, weekly, monthly time series and hourly peak analysis).
* Settlement health and channel failure root-cause analysis.

### 3. Merchant Analytics
* Merchant volume, gross revenue throughput, and average ticket size.
* Category-wise risk assessment (Grocery, Dining, Electronics, Travel, Luxury, Gambling, Crypto).
* Merchant fraud exposure and category fraud incident density.

### 4. Fraud Analytics & Risk Management
* Rule-based composite scoring engine evaluating velocity bursts, transaction amount spikes, unusual locations, high-risk merchants, failed attempts, and device signatures.
* Forensic queue for suspicious transactions with detailed detection reasons.
* Geographic fraud density mapping and hotspot tracking.

---

## 🏗️ System Architecture

```text
                 ┌────────────────────────────────┐
                 │  Synthetic Data Engine         │
                 │  (python/generate_data.py)     │
                 └───────────────┬────────────────┘
                                 │
                                 ▼
                 ┌────────────────────────────────┐
                 │  Data Cleaning & Quality Audit │
                 │  (python/clean_data.py)        │
                 └───────────────┬────────────────┘
                                 │
                                 ▼
                 ┌────────────────────────────────┐
                 │  Rule-Based Fraud Engine       │
                 │  (python/fraud_detection.py)   │
                 └───────────────┬────────────────┘
                                 │
                                 ▼
                 ┌────────────────────────────────┐
                 │  PostgreSQL / SQLite Database  │
                 │  (database/db_manager.py)      │
                 └───────────────┬────────────────┘
                                 │
                ┌────────────────┴────────────────┐
                ▼                                 ▼
       ┌─────────────────┐               ┌─────────────────┐
       │ SQL Analytics   │               │ Python EDA      │
       │ (36 SQL Queries │               │ (Jupyter / EDA) │
       │  & 6 Views)     │               └────────┬────────┘
       └────────┬────────┘                        │
                │                                 │
                └────────────────┬────────────────┘
                                 ▼
                 ┌────────────────────────────────┐
                 │  Interactive Streamlit App     │
                 │  (app.py & dashboard/ modules) │
                 └───────────────┬────────────────┘
                                 │
                                 ▼
                 ┌────────────────────────────────┐
                 │  Automated Business Insights   │
                 │  & Risk Policy Recommendations │
                 └────────────────────────────────┘
```

---

## 🗄️ Database Schema & ER Diagram

```text
┌─────────────────┐       1:N       ┌─────────────────┐       1:N       ┌─────────────────┐
│    CUSTOMERS    ├────────────────►│    ACCOUNTS     ├────────────────►│      CARDS      │
├─────────────────┤                 ├─────────────────┤                 ├─────────────────┤
│ customer_id (PK)│                 │ account_id (PK) │                 │ card_id (PK)    │
│ first_name      │                 │ customer_id(FK) │                 │ customer_id(FK) │
│ last_name       │                 │ account_type    │                 │ account_id (FK) │
│ gender          │                 │ branch          │                 │ card_type       │
│ date_of_birth   │                 │ account_open_dt │                 │ card_network    │
│ city, state     │                 │ account_status  │                 │ issue_date      │
│ occupation      │                 │ current_balance │                 │ expiry_date     │
│ income          │                 │ credit_limit    │                 │ card_status     │
│ customer_since  │                 └────────┬────────┘                 └────────┬────────┘
└─────────────────┘                          │                                   │
                                             │ 1:N                               │ 0..1:N
                                             ▼                                   ▼
┌─────────────────┐       0..1:N    ┌─────────────────┐       1:1       ┌─────────────────┐
│    MERCHANTS    ├────────────────►│  TRANSACTIONS   ├────────────────►│  FRAUD_ALERTS   │
├─────────────────┤                 ├─────────────────┤                 ├─────────────────┤
│ merchant_id(PK) │                 │ transaction_id  │                 │ fraud_id (PK)   │
│ merchant_name   │                 │ account_id (FK) │                 │ transaction_id  │
│ merchant_cat    │                 │ card_id (FK)    │                 │ fraud_type      │
│ city, state     │                 │ merchant_id(FK) │                 │ fraud_score     │
│ country         │                 │ transaction_date│                 │ risk_level      │
│ risk_level      │                 │ transaction_type│                 │ alert_status    │
└─────────────────┘                 │ transaction_amt │                 │ detection_reason│
                                    │ payment_method  │                 │ created_at      │
                                    │ trans_status    │                 └─────────────────┘
                                    │ location        │
                                    │ device_type     │
                                    └─────────────────┘
```

---

## 🛡️ Fraud Detection & Risk Scoring Engine

The fraud engine implements a rule-based weighted model evaluating 6 distinct risk behaviors:

| Fraud Rule Indicator | Point Weight | Trigger Condition |
| :--- | :---: | :--- |
| **Unusual Amount** | **+25** | Amount > 3.5x customer's historical mean or > ₹75,000 |
| **Rapid Transactions** | **+25** | Consecutive transaction on same account within 180 seconds |
| **Unusual Location** | **+20** | Originating from known foreign/anomalous hubs or out-of-state travel |
| **High-Risk Merchant** | **+15** | Merchant categorized as High/Critical risk (Gaming, Crypto, Luxury) |
| **Multiple Failed Attempts** | **+10** | 2+ consecutive failed transactions in the preceding 10 minutes |
| **Unusual Device** | **+10** | Unrecognized or unverified device signature (`UNKNOWN`) |

**Maximum Composite Score**: `100`

### Risk Tier Mapping
* `0 – 20`: **LOW**
* `21 – 40`: **MEDIUM**
* `41 – 70`: **HIGH**
* `71 – 100`: **CRITICAL**

---

## 📊 SQL Analytics Suite (36 Queries & 6 Views)

The repository provides 36 analytical SQL queries divided across three complexity tiers:

### 1. Basic SQL Analysis (`sql/basic_queries.sql`)
* **Q1–Q4**: Total counts of customers, accounts, cards, and merchants.
* **Q5–Q6**: Total transaction volume and cumulative gross value transacted.
* **Q7–Q9**: Successful, failed, and pending transaction counts and ratios.
* **Q10**: Total fraud alerts, unique flagged transactions, and critical risk counts.

### 2. Intermediate SQL Analysis (`sql/intermediate_queries.sql`)
* **Q11–Q12**: Monthly transaction volume and monthly value trends.
* **Q13**: Average transaction ticket size by payment method and type.
* **Q14–Q15**: Top 10 customers and top 10 merchants by transacted value.
* **Q16–Q17**: Transaction distribution by payment method and transaction type.
* **Q18–Q19**: Transaction volume and fraud alert density by state.
* **Q20**: Customer spending behavior across occupation and income tiers.
* **Q21**: Merchant category revenue and fraud incident rates.
* **Q22**: Channel failure rate and failed amount exposure.
* **Q23–Q24**: Monthly fraud rate trends and fraud rates by payment method.

### 3. Advanced SQL Analysis (`sql/advanced_queries.sql`)
* **Q25**: Customer spending ranking using `DENSE_RANK() OVER (ORDER BY total_spent DESC)`.
* **Q26**: Merchant volume ranking by category using `RANK() OVER (PARTITION BY category)`.
* **Q27**: Identification of customers spending above the portfolio benchmark average.
* **Q28**: Detection of transactions significantly above customer's historical average using `AVG() OVER (PARTITION BY customer_id)`.
* **Q29**: Rapid consecutive transaction detection using `LAG()` window function.
* **Q30**: Identification of customers with multiple consecutive failed attempts.
* **Q31**: Month-over-Month (MoM) transaction volume and value growth using `LAG()`.
* **Q32**: Rolling 7-day transaction volume and moving average value calculation.
* **Q33**: High-risk merchant profiling and fraud incident clustering.
* **Q34**: Detection of accounts with multiple recurring fraud alerts.
* **Q35**: Top 20 highest-value suspicious transactions in High and Critical risk tiers.
* **Q36**: Customer Lifetime Value (CLV) calculation and tier segmentation (VIP, High, Medium, Low).

### 4. Analytical Views (`database/views.sql`)
* `monthly_transaction_summary`
* `customer_transaction_summary`
* `merchant_performance`
* `fraud_transaction_summary`
* `location_fraud_summary`
* `customer_risk_summary`

---

## 🧹 Python Data Cleaning & Quality Assurance

Running `python python/clean_data.py` executes an automated audit verifying:
* **Primary Key Uniqueness**: 100% unique primary keys across all 6 entities.
* **Referential Integrity**: Zero orphan records across all foreign key relationships.
* **Domain Validation**: Verification of all categorical values (`transaction_type`, `payment_method`, `status`, `risk_level`, `card_network`).
* **Value Range Checks**: Validation against negative transaction amounts or invalid statuses.
* **Outlier Profiling**: Statistical IQR profiling on transaction amounts.
* **Report Generation**: Exports `reports/data_quality_report.json` with an overall data quality score of **100.0/100**.

---

## 💻 Interactive Streamlit Dashboard

Launch the application with:
```bash
streamlit run app.py
```

### Dashboard Pages
1. **🏛️ Executive Overview**: Macro KPI cards, monthly volume/value dual-axis chart, transaction status donut chart, and monthly fraud rate trend.
2. **💳 Transaction Analytics**: Payment channel distributions, transaction type value shares, daily temporal volume flows, top 10 customers/merchants, and interactive transaction search explorer.
3. **👥 Customer Analytics**: Active customer metrics, dynamic customer segmentation (VIP, High, Medium, Low), spend distributions, income vs. spend scatter plots, and VIP leaderboard.
4. **🛡️ Fraud Analytics**: Fraud KPIs, risk tier breakdown (Critical, High, Medium, Low), triggered rule distributions, geographic fraud hotspots, fraud score histogram (0–100), and interactive forensic suspicious transaction queue.
5. **💡 Business Insights**: Real-time dynamically computed business narratives (MoM growth, customer concentration %, high-risk merchant share %, UPI penetration %, geographic hotspots, and actionable strategic recommendations).

---

## 📂 Project Folder Structure

```text
banking-transaction-fraud-analytics/
│
├── app.py                      # Main Streamlit Dashboard application
├── requirements.txt            # Python dependencies
├── README.md                   # Complete documentation & portfolio guide
├── .env.example                # Database connection environment template
├── .gitignore                  # Git exclusions
│
├── data/                       # CSV datasets (100k+ records)
│   ├── customers.csv
│   ├── accounts.csv
│   ├── cards.csv
│   ├── merchants.csv
│   ├── transactions.csv
│   └── fraud_alerts.csv
│
├── database/                   # Schema, views, and DB connection manager
│   ├── schema.sql              # Table DDL, constraints, and indexes
│   ├── views.sql               # 6 analytical SQL views
│   ├── insert_data.sql         # PostgreSQL bulk loading script
│   └── db_manager.py           # Unified PostgreSQL / SQLite connection engine
│
├── sql/                        # 36 Analytical SQL Queries
│   ├── basic_queries.sql       # Queries 1–10 (Macro KPIs & Counts)
│   ├── intermediate_queries.sql# Queries 11–24 (Groupings, Trends, Distributions)
│   └── advanced_queries.sql    # Queries 25–36 (Window Functions, CTEs, LAG, RANK)
│
├── python/                     # Core Python analytics & data pipelines
│   ├── generate_data.py        # High-performance synthetic data generator
│   ├── clean_data.py           # Automated data validation & cleaning pipeline
│   └── fraud_detection.py      # Rule-based fraud scoring & alert engine
│
├── notebooks/                  # Jupyter Exploratory Data Analysis
│   └── banking_analysis.ipynb  # Comprehensive EDA, SQL execution & visualizations
│
├── dashboard/                  # Streamlit Multi-Page Analytics Modules
│   ├── data_loader.py          # Fast cached data loader
│   ├── overview.py             # Page 1: Executive Overview
│   ├── transactions.py         # Page 2: Transaction Analytics
│   ├── customers.py            # Page 3: Customer Analytics
│   ├── fraud.py                # Page 4: Fraud Analytics
│   └── insights.py             # Page 5: Dynamic Business Insights
│
└── reports/                    # Generated data audit reports
    └── data_quality_report.json
```

---

## 🚀 Installation & Execution Guide

### 1. Clone the Repository
```bash
git clone <repository-url>
cd banking-transaction-fraud-analytics
```

### 2. Create and Activate Virtual Environment
On Windows:
```bash
python -m venv venv
venv\Scripts\activate
```
On macOS / Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Generate Synthetic Banking Dataset
```bash
python python/generate_data.py
```

### 5. Run Fraud Detection Engine
```bash
python python/fraud_detection.py
```

### 6. Run Data Cleaning & Quality Audit
```bash
python python/clean_data.py
```

### 7. Initialize Database (PostgreSQL or SQLite)
By default, the system automatically initializes a local SQLite database (`database/banking_analytics.db`). To configure PostgreSQL, copy `.env.example` to `.env` and set your credentials:
```env
DB_TYPE=postgresql
DB_HOST=localhost
DB_PORT=5432
DB_NAME=banking_analytics
DB_USER=postgres
DB_PASSWORD=your_password
```
Then initialize the database:
```bash
python database/db_manager.py
```

### 8. Launch the Dashboard
You have two options to launch the interactive UI:

#### Option A: Dedicated Cyber Command Center Web Server (Recommended for Lovable / Cyber UI)
```bash
python server.py
```
Open **`http://localhost:3000`** in your browser.

#### Option B: Streamlit Full Analytics Application
```bash
streamlit run app.py
```
Open **`http://localhost:8501`** (or `http://localhost:8502`).

---

## 🎯 Business Questions Answered

* **Customer**: Who are our highest-value customers? How does spending correlate with income? Which customers exhibit recurring suspicious activities?
* **Transactions**: What is the monthly transaction volume and gross transacted value? Which payment methods carry the highest volume? What percentage of transactions fail?
* **Merchants**: Which merchants generate the highest sales? Which merchant categories have elevated fraud rates?
* **Fraud**: What is the overall portfolio fraud rate? Which locations are primary fraud hotspots? What are the most common fraud patterns and risk score distributions?

---

## 💼 Resume & Portfolio Description

**Banking Transaction & Fraud Analytics System**  
*Built an end-to-end banking analytics and fraud intelligence platform using **PostgreSQL, SQLite, Python, Pandas, Plotly, and Streamlit** to analyze **100,000+ synthetic transactions**, customer behavior, and merchant performance.*  
* *Developed **36 production-grade SQL queries using CTEs, Window Functions (`LAG`, `RANK`, `DENSE_RANK`, `AVG() OVER()`), and 6 analytical views** for portfolio KPIs, MoM growth, and velocity anomaly detection.*
* *Engineered a **6-factor rule-based fraud scoring engine (0–100 score)** that classified 10,000+ fraud alerts across Low, Medium, High, and Critical risk tiers.*
* *Built an **interactive 5-page Streamlit dashboard** featuring dynamic multi-dimensional filters, real-time KPI metrics, Plotly visualizations, and automated dynamic business insights.*
