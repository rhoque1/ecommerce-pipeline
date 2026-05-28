import os
import psycopg2
import pandas as pd
from dotenv import load_dotenv
from psycopg2 import sql

load_dotenv(override=True)

def get_pg_connection():
    return psycopg2.connect(
        host=os.getenv("PG_HOST"),
        port=os.getenv("PG_PORT"),
        database=os.getenv("PG_DATABASE"),
        user=os.getenv("PG_USER"),
        password=os.getenv("PG_PASSWORD")
    )

def create_tables():
    conn = get_pg_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id VARCHAR PRIMARY KEY,
            created_at TIMESTAMPTZ,
            acquisition_channel VARCHAR,
            email_domain VARCHAR,
            country VARCHAR
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id VARCHAR PRIMARY KEY,
            user_id VARCHAR,
            session_id VARCHAR,
            order_date TIMESTAMPTZ,
            revenue FLOAT,
            discount_code VARCHAR,
            items_count INTEGER,
            payment_method VARCHAR
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS events (
            event_id VARCHAR PRIMARY KEY,
            user_id VARCHAR,
            session_id VARCHAR,
            event_type VARCHAR,
            event_timestamp TIMESTAMPTZ,
            device VARCHAR,
            country VARCHAR,
            page VARCHAR,
            is_guest BOOLEAN
        );
    """)

    conn.commit()
    cursor.close()
    conn.close()
    print("Tables created successfully")

def load_table(df, table_name):
    conn = get_pg_connection()
    cursor = conn.cursor()

    # clear existing data
    cursor.execute(f"TRUNCATE TABLE {table_name}")

    # insert rows one by one
    for _, row in df.iterrows():
        columns = list(row.index)
        values = list(row.values)
        insert_query = sql.SQL("INSERT INTO {} ({}) VALUES ({})").format(
            sql.Identifier(table_name),
            sql.SQL(", ").join(map(sql.Identifier, columns)),
            sql.SQL(", ").join(sql.Placeholder() * len(values))
        )
        cursor.execute(insert_query, values)

    conn.commit()
    cursor.close()
    conn.close()
    print(f"Loaded {len(df)} rows into {table_name}")

def load_all(users_df, orders_df, events_df):
    create_tables()
    load_table(users_df, "users")
    load_table(orders_df, "orders")
    load_table(events_df, "events")