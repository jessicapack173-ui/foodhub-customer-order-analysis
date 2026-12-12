"""Reusable helpers for the FoodHub order analysis."""
from pathlib import Path
import pandas as pd

REQUIRED_COLUMNS = {
    "order_id", "customer_id", "restaurant_name", "cuisine_type",
    "cost_of_the_order", "day_of_the_week", "rating",
    "food_preparation_time", "delivery_time",
}

def load_orders(path: str | Path = "data/raw/foodhub_order.csv") -> pd.DataFrame:
    """Load the FoodHub CSV and verify the expected schema."""
    df = pd.read_csv(path)
    missing = REQUIRED_COLUMNS.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    return df

def add_total_time(df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy with total order time in minutes."""
    result = df.copy()
    result["total_time"] = result["food_preparation_time"] + result["delivery_time"]
    return result

def summary(df: pd.DataFrame) -> dict:
    """Return a compact project summary."""
    ratings = pd.to_numeric(df["rating"], errors="coerce")
    return {
        "orders": int(len(df)),
        "customers": int(df["customer_id"].nunique()),
        "restaurants": int(df["restaurant_name"].nunique()),
        "cuisines": int(df["cuisine_type"].nunique()),
        "average_order_cost": float(df["cost_of_the_order"].mean()),
        "average_rating": float(ratings.mean()),
    }

if __name__ == "__main__":
    orders = load_orders()
    for key, value in summary(orders).items():
        print(f"{key}: {value}")
