import os
from dotenv import load_dotenv
from google.cloud import bigquery

load_dotenv(override=True)

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")

client = bigquery.Client(project=os.getenv("GCP_PROJECT_ID"))

print("Connected to BigQuery successfully!")
print(f"Project: {client.project}")

datasets = list(client.list_datasets(project=os.getenv("GCP_PROJECT_ID")))
print(f"Datasets found: {[d.dataset_id for d in datasets]}")