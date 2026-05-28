# E-Commerce Analytics Pipeline

An end-to-end data engineering project that generates synthetic e-commerce data, ingests it into BigQuery, runs a Python ETL pipeline into a PostgreSQL warehouse, and performs advanced SQL analytics to surface funnel drop-offs and cohort retention patterns.

---

## Architecture
Synthetic Data → BigQuery (raw) → Python ETL Pipeline → PostgreSQL (warehouse) → SQL Analytics

---

## Project Structure
ecommerce-pipeline/
├── generators/
│   ├── generate_data.py        # Synthetic data generation
│   └── upload_to_bigquery.py   # Upload raw data to BigQuery
├── pipeline/
│   ├── extract.py              # Pull data from BigQuery
│   ├── transform.py            # Clean and normalize data
│   ├── load.py                 # Load into PostgreSQL warehouse
│   └── run_pipeline.py         # Orchestrator — runs full ETL
├── sql/
│   ├── funnel_analysis.sql     # Checkout funnel drop-off analysis
│   ├── cohort_retention.sql    # Monthly cohort retention study
│   ├── run_queries.py          # Execute SQL against warehouse
│   └── visualize.py            # Matplotlib/Seaborn charts
├── requirements.txt
└── README.md

---

## Key Findings

### Funnel Analysis
| Stage | Users | Conversion Rate |
|---|---|---|
| page_view | 3,808 | 100% |
| product_view | 2,856 | 75% |
| add_to_cart | 2,100 | 55% |
| begin_checkout | 1,712 | 45% |
| add_payment_info | 1,403 | 37% |
| purchase | 1,104 | 29% |

Significant drop-off identified between begin_checkout and add_payment_info — actionable signal for the product team.

### Cohort Retention
- Early cohorts (2024) retain at 14-28% after month 1
- Recent cohorts (2026) retain at 60-70% after month 1
- Retention heatmap visualizes decay patterns across all cohorts

---

## SQL Techniques Used
- **CTEs** — multi-step funnel logic broken into readable sequential stages
- **Window Functions** — cohort sizing and retention rate calculations
- **Non-linear funnel analysis** — tracks whether each event ever occurred per user rather than assuming sequential order
- **NULLIF** — safe division to handle zero-value edge cases

---

## Data Pipeline Details

### Transformation Layer
- Deduplication across all three tables
- UTC timestamp normalization
- Guest user flagging via is_guest boolean
- Null user_id fallback to session_id
- Invalid revenue row removal

### Why BigQuery + PostgreSQL?
BigQuery serves as the raw data landing zone — exactly how production systems work where apps dump events into a cloud warehouse. PostgreSQL serves as the curated analytics layer where clean, structured data lives for querying.

---

## Setup

### Prerequisites
- Python 3.10+
- PostgreSQL installed locally
- Google Cloud account with BigQuery enabled

### Installation

```bash
git clone https://github.com/rhoque1/ecommerce-pipeline.git
cd ecommerce-pipeline
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

### Configuration
Create a `.env` file in the root:
GCP_PROJECT_ID=your-project-id
BIGQUERY_DATASET=ecommerce_raw
GOOGLE_APPLICATION_CREDENTIALS=path/to/credentials.json
PG_HOST=localhost
PG_PORT=5432
PG_DATABASE=ecommerce_warehouse
PG_USER=postgres
PG_PASSWORD=your-password

### Run

```bash
# Generate and upload data to BigQuery
python generators/generate_data.py
python generators/upload_to_bigquery.py

# Run the full ETL pipeline
python -m pipeline.run_pipeline

# Run SQL analytics and visualizations
python sql/run_queries.py
python sql/visualize.py
```

---

## Visualizations

### Funnel Analysis
![Funnel Analysis](data/funnel_analysis.png)

### Cohort Retention
![Cohort Retention](data/cohort_retention.png)

---

## Tech Stack
Python 3 · BigQuery · PostgreSQL · Pandas · psycopg2 · SQLAlchemy · Matplotlib · Seaborn · Faker