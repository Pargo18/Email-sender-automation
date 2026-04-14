import pandas as pd


def group_titles_by_tool(df: pd.DataFrame) -> dict[str, list[str]]:
    if df.empty:
        return {}
    grouped = df.groupby("saas_tool")["title"].apply(list)
    return grouped.to_dict()
