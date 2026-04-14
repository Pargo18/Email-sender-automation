import pandas as pd


def filter_by_points(df: pd.DataFrame, min_points: int = 0) -> pd.DataFrame:
    if df.empty:
        return df
    return df[df["points"] >= min_points].reset_index(drop=True)


def filter_by_date(df: pd.DataFrame, date: str) -> pd.DataFrame:
    if df.empty:
        return df
    return df[df["date"] == date].reset_index(drop=True)


def deduplicate(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df
    return df.drop_duplicates(subset=["link"]).reset_index(drop=True)


def sort_by_points(df: pd.DataFrame, ascending: bool = False) -> pd.DataFrame:
    if df.empty:
        return df
    return df.sort_values("points", ascending=ascending).reset_index(drop=True)
