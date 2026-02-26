import pandas as pd


def load_data(path: str) -> pd.DataFrame:
    """
    Load dataset from given path.
    """
    return pd.read_csv(path)


def handle_missing_income(df: pd.DataFrame) -> pd.DataFrame:
    """
    Fill missing income values with median.
    """
    df["Income"] = df["Income"].fillna(df["Income"].median())
    return df


def remove_outliers(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove extreme outliers in Income and Age.
    """
    df = df[(df["Income"] < 200000)]
    df = df[(df["Age"] < 100)]
    return df