import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pipeline.extract import extract_all
from pipeline.transform import transform_all
from pipeline.load import load_all

def run_pipeline():
    print("=" * 50)
    print("STARTING PIPELINE")
    print("=" * 50)

    print("\n[1/3] EXTRACTING FROM BIGQUERY...")
    users_df, orders_df, events_df = extract_all()

    print("\n[2/3] TRANSFORMING DATA...")
    users_df, orders_df, events_df = transform_all(users_df, orders_df, events_df)

    print("\n[3/3] LOADING INTO POSTGRESQL...")
    load_all(users_df, orders_df, events_df)

    print("\n" + "=" * 50)
    print("PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 50)

if __name__ == "__main__":
    run_pipeline()