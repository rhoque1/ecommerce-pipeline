import os
import psycopg2
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv(override=True)

def get_pg_connection():
    url = f"postgresql+psycopg2://{os.getenv('PG_USER')}:{os.getenv('PG_PASSWORD')}@{os.getenv('PG_HOST')}:{os.getenv('PG_PORT')}/{os.getenv('PG_DATABASE')}"
    return create_engine(url)


def run_query(filename):
    with open(filename, "r") as f:
        query = f.read()
    
    engine = get_pg_connection()
    with engine.connect() as conn:
        df = pd.read_sql_query(query, conn)
    return df

if __name__ == "__main__":
    print("=" * 50)
    print("FUNNEL ANALYSIS")
    print("=" * 50)
    funnel_df = run_query("sql/funnel_analysis.sql")
    print(funnel_df.to_string(index=False))
    print("\n" + "=" * 50)
    print("COHORT RETENTION ANALYSIS")
    print("=" * 50)
    cohort_df = run_query("sql/cohort_retention.sql")
    print(cohort_df.to_string(index=False))