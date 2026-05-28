import os
import psycopg2
from dotenv import load_dotenv

load_dotenv(override=True)

conn = psycopg2.connect(
    host=os.getenv("PG_HOST"),
    port=os.getenv("PG_PORT"),
    database=os.getenv("PG_DATABASE"),
    user=os.getenv("PG_USER"),
    password=os.getenv("PG_PASSWORD")
)

print("Connected to PostgreSQL successfully!")
print(f"Database: {conn.info.dbname}")
print(f"User: {conn.info.user}")

conn.close()