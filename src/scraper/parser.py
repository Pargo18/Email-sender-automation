from src.utils.date_utils import timestamp_to_date


def parse_hit(hit: dict, keyword: str) -> dict:
    object_id = hit.get("objectID", "")
    url = hit.get("url") or f"https://news.ycombinator.com/item?id={object_id}"

    return {
        "date": timestamp_to_date(hit.get("created_at_i", 0)),
        "saas_tool": keyword,
        "title": hit.get("title", ""),
        "link": url,
        "points": hit.get("points", 0),
        "comments": hit.get("num_comments", 0),
    }


def parse_hits(hits: list[dict], keyword: str) -> list[dict]:
    return [parse_hit(hit, keyword) for hit in hits]
