import datetime
import pandas as pd


def calculate_age(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate age dynamically using current year.
    """
    current_year = datetime.datetime.now().year
    df["Age"] = current_year - df["Year_Birth"]
    return df


def calculate_customer_tenure(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate number of days since customer joined.
    """
    df["Dt_Customer"] = pd.to_datetime(df["Dt_Customer"], dayfirst=True)
    df["Customer_Tenure"] = (datetime.datetime.now() - df["Dt_Customer"]).dt.days
    return df


def calculate_total_spending(df: pd.DataFrame) -> pd.DataFrame:
    """
    Combine all spending columns into Total_Spending.
    """
    spending_cols = [
        "MntWines", "MntFruits", "MntMeatProducts",
        "MntFishProducts", "MntSweetProducts", "MntGoldProds"
    ]

    df["Total_Spending"] = df[spending_cols].sum(axis=1)
    return df