import pandas as pd

def transform_users(users_df):
    print("Transforming users...")
    
    # drop duplicates
    users_df = users_df.drop_duplicates(subset=["user_id"])
    
    # convert timestamps to UTC
    users_df["created_at"] = pd.to_datetime(users_df["created_at"], utc=True)
    
    print(f"Users after transform: {len(users_df)}")
    return users_df

def transform_orders(orders_df):
    print("Transforming orders...")
    
    # drop duplicates
    orders_df = orders_df.drop_duplicates(subset=["order_id"])
    
    # convert timestamps to UTC
    orders_df["order_date"] = pd.to_datetime(orders_df["order_date"], utc=True)
    
    # fill null discount codes
    orders_df["discount_code"] = orders_df["discount_code"].fillna("NONE")
    
    # remove negative or zero revenue rows
    orders_df = orders_df[orders_df["revenue"] > 0]
    
    print(f"Orders after transform: {len(orders_df)}")
    return orders_df

def transform_events(events_df):
    print("Transforming events...")
    
    # remove duplicate events
    events_df = events_df.drop_duplicates(subset=["event_id"]).copy()
    
    # convert timestamps to UTC
    events_df["event_timestamp"] = pd.to_datetime(events_df["event_timestamp"], utc=True)
    
    # flag guest users instead of dropping them
    events_df["is_guest"] = events_df["user_id"].isna()
    
    # fill null user_ids with session_id as fallback
    events_df["user_id"] = events_df["user_id"].fillna(events_df["session_id"])
    
    print(f"Events after transform: {len(events_df)}")
    print(f"Guest events: {events_df['is_guest'].sum()}")
    print(f"Remaining duplicates: {events_df['event_id'].duplicated().sum()}")
    return events_df

def transform_all(users_df, orders_df, events_df):
    users_df = transform_users(users_df)
    orders_df = transform_orders(orders_df)
    events_df = transform_events(events_df)
    return users_df, orders_df, events_df