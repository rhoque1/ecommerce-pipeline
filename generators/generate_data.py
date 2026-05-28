import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()
random.seed(42)
Faker.seed(42)

def generate_users(n=1000):
    users = []
    for i in range(n):
        created_at = fake.date_time_between(start_date="-2y", end_date="now")
        users.append({
            "user_id": f"usr_{i+1:04d}",
            "created_at": created_at,
            "acquisition_channel": random.choice([
                "paid_search", "organic", "email_campaign",
                "social_media", "referral"
            ]),
            "email_domain": fake.free_email_domain(),
            "country": random.choice(["US", "US", "US", "CA", "UK", "AU"])
        })
    return pd.DataFrame(users)

def generate_orders(users_df, n=5000):
    orders = []
    user_ids = users_df["user_id"].tolist()
    user_dates = dict(zip(users_df["user_id"], users_df["created_at"]))

    for i in range(n):
        user_id = random.choice(user_ids)
        order_date = fake.date_time_between(
            start_date=user_dates[user_id],
            end_date="now"
        )
        orders.append({
            "order_id": f"ord_{i+1:05d}",
            "user_id": user_id,
            "session_id": f"sess_{random.randint(10000, 99999)}",
            "order_date": order_date,
            "revenue": round(random.uniform(10.00, 500.00), 2),
            "discount_code": random.choice([None, None, None, "SAVE10", "WELCOME20"]),
            "items_count": random.randint(1, 10),
            "payment_method": random.choice([
                "credit_card", "credit_card", "paypal", "apple_pay", "google_pay"
            ])
        })
    return pd.DataFrame(orders)


def generate_events(users_df, orders_df, n=50000):
    events = []
    user_ids = users_df["user_id"].tolist()
    user_dates = dict(zip(users_df["user_id"], users_df["created_at"]))

    funnel_steps = [
        "page_view",
        "product_view",
        "add_to_cart",
        "begin_checkout",
        "add_payment_info",
        "purchase"
    ]

    for i in range(n):
        user_id = random.choice(user_ids)

        # intentional nulls for guest users
        if random.random() < 0.15:
            user_id = None

        session_id = f"sess_{random.randint(10000, 99999)}"
        event_timestamp = fake.date_time_between(
            start_date="-1y",
            end_date="now"
        )

        # drop off probability increases at payment step
        step = random.choices(funnel_steps, weights=[40, 25, 15, 10, 6, 4])[0]

        events.append({
            "event_id": f"evt_{i+1:06d}",
            "user_id": user_id,
            "session_id": session_id,
            "event_type": step,
            "event_timestamp": event_timestamp,
            "device": random.choice(["mobile", "mobile", "desktop", "tablet"]),
            "country": random.choice(["US", "US", "US", "CA", "UK", "AU"]),
            "page": f"/product/{fake.slug()}"
        })

    # intentional duplicates — about 2% of rows
    duplicates = random.sample(events, int(n * 0.02))
    events.extend(duplicates)

    return pd.DataFrame(events)

def save_to_csv(users_df, orders_df, events_df):
    import os
    os.makedirs("data", exist_ok=True)
    users_df.to_csv("data/users.csv", index=False)
    orders_df.to_csv("data/orders.csv", index=False)
    events_df.to_csv("data/events.csv", index=False)
    print("\nSaved all tables to data/")

if __name__ == "__main__":
    users_df = generate_users()
    print(f"Generated {len(users_df)} users")

    orders_df = generate_orders(users_df)
    print(f"Generated {len(orders_df)} orders")

    events_df = generate_events(users_df, orders_df)
    print(f"Generated {len(events_df)} events")
    print(f"Null user_ids: {events_df['user_id'].isna().sum()}")
    print(f"Duplicate event_ids: {events_df['event_id'].duplicated().sum()}")

    save_to_csv(users_df, orders_df, events_df)