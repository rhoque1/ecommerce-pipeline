import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv(override=True)

def get_engine():
    url = f"postgresql+psycopg2://{os.getenv('PG_USER')}:{os.getenv('PG_PASSWORD')}@{os.getenv('PG_HOST')}:{os.getenv('PG_PORT')}/{os.getenv('PG_DATABASE')}"
    return create_engine(url)

def run_query(filename):
    with open(filename, "r") as f:
        query = f.read()
    engine = get_engine()
    with engine.connect() as conn:
        df = pd.read_sql_query(query, conn)
    return df

def plot_funnel(df):
    plt.figure(figsize=(10, 6))
    colors = ['#2ecc71' if i == 0 else '#e74c3c' if df['conversion_rate'].iloc[i] < df['conversion_rate'].iloc[i-1] - 10 else '#3498db' for i in range(len(df))]
    
    bars = plt.barh(df['funnel_stage'], df['users'], color=colors)
    
    for bar, rate in zip(bars, df['conversion_rate']):
        plt.text(
            bar.get_width() + 50,
            bar.get_y() + bar.get_height() / 2,
            f"{rate}%",
            va='center',
            fontsize=11,
            fontweight='bold'
        )
    
    plt.xlabel("Number of Users", fontsize=12)
    plt.title("E-Commerce Checkout Funnel Analysis", fontsize=16, fontweight='bold')
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig("data/funnel_analysis.png", dpi=150)
    print("Saved funnel chart to data/funnel_analysis.png")
    plt.show()

if __name__ == "__main__":
    print("Loading funnel data...")
    funnel_df = run_query("sql/funnel_analysis.sql")
    plot_funnel(funnel_df)