import requests
import pandas as pd
from src.config import ScraperConfig
from src.scraper.parser import parse_hits
from src.scraper.filters import deduplicate
from src.utils.logger import get_logger

logger = get_logger(__name__)


def fetch_page(base_url: str, keyword: str, page: int, tags: str) -> dict | None:
    params = {"query": keyword, "tags": tags, "page": page}
    try:
        response = requests.get(base_url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        logger.warning(f"Failed to fetch page {page} for '{keyword}': {e}")
        return None


def scrape_keyword(base_url: str, keyword: str, max_pages: int, tags: str) -> list[dict]:
    results = []
    for page in range(max_pages):
        data = fetch_page(base_url, keyword, page, tags)
        if data is None:
            continue
        hits = parse_hits(data.get("hits", []), keyword)
        results.extend(hits)
    return results


def scrape_hackernews(keywords: list[str], config: ScraperConfig) -> pd.DataFrame:
    logger.info(f"Scraping Hacker News for {len(keywords)} keywords")
    all_results = []
    for keyword in keywords:
        results = scrape_keyword(config.base_url, keyword, config.max_pages, config.tags)
        all_results.extend(results)
        logger.debug(f"  '{keyword}': {len(results)} hits")

    df = pd.DataFrame(all_results)
    if not df.empty:
        df = deduplicate(df)
    logger.info(f"Total results after dedup: {len(df)}")
    return df
