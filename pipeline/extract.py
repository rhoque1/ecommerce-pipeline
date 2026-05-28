import os
import pandas as pd
from dotenv import load_dotenv
from google.cloud import bigquery

load_dotenv(override=True)

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")

client = bigquery.Client(project=os.getenv("GCP_PROJECT_ID"))
dataset_id = os.getenv("BIGQUERY_DATASET")

def extract_table(table_name):
    query = f"""
        SELECT *
        FROM `{os.getenv('GCP_PROJECT_ID')}.{dataset_id}.{table_name}`
    """
    df = client.query(query).to_dataframe()
    return df

def extract_all():
    users_df = extract_table("users")
    orders_df = extract_table("orders")
    events_df = extract_table("events")
    return users_df, orders_df, events_df

if __name__ == "__main__":
    users_df, orders_df, events_df = extract_all()
    print("\nSample users:")
    print(users_df.head())
    print("\nSample events:")
    