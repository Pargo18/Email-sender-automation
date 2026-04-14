import argparse
from src.config import load_config, DEFAULT_SAAS_TOOLS
from src.scraper import scrape_hackernews
from src.summarizer import summarize_dataframe
from src.email import send_emails
from src.utils.logger import setup_logging, get_logger
from src.utils.validators import validate_keywords

logger = get_logger(__name__)


def parse_args():
    parser = argparse.ArgumentParser(description="SaaS Trend Email Automation")
    parser.add_argument("--dry-run", action="store_true", help="Scrape and summarize without sending emails")
    parser.add_argument("--max-pages", type=int, default=None, help="Override max pages to scrape per keyword")
    return parser.parse_args()


def main():
    setup_logging()
    args = parse_args()
    config = load_config()

    if args.max_pages is not None:
        config.scraper.max_pages = args.max_pages

    keywords = DEFAULT_SAAS_TOOLS
    validate_keywords(keywords)

    logger.info("Starting SaaS trend pipeline")

    df = scrape_hackernews(keywords, config.scraper)
    summary = summarize_dataframe(df, config.summarizer)

    if args.dry_run:
        logger.info("Dry run — printing summary instead of emailing")
        print("\n" + summary)
        return

    results = send_emails(summary, config.email)
    logger.info(f"Pipeline complete: {len(results['sent'])} emails sent")


if __name__ == "__main__":
    main()
