from datetime import datetime


def timestamp_to_date(timestamp: int) -> str:
    return datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d")


def today_str() -> str:
    return datetime.today().strftime("%Y-%m-%d")
