import os
import pandas as pd
from dotenv import load_dotenv
from google.cloud import bigquery

load_dotenv(override=True)

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")

client = bigquery.Client(project=os.getenv("GCP_PROJECT_ID"))
dataset_id = os.getenv("BIGQUERY_DATASET")

def upload_table(df, table_name):
    table_ref = f"{os.getenv('GCP_PROJECT_ID')}.{dataset_id}.{table_name}"
    job_config = bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE")
    job = client.load_table_from_dataframe(df, table_ref, job_config=job_config)
    job.result()
    print(f"Uploaded {len(df)} rows to {table_ref}")

if __name__ == "__main__":
    print("Loading CSVs...")
    users_df = pd.read_csv("data/users.csv")
    orders_df = pd.read_csv("data/orders.csv")
    events_df = pd.read_csv("data/events.csv")

    print("Uploading to BigQuery...")
    upload_table(users_df, "users")
    upload_table(orders_df, "orders")
    upload_table(events_df, "events")

    print("\nAll tables uploaded successfully!")