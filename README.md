# Email Sender Automation

Automated pipeline that scrapes Hacker News for SaaS tool mentions, generates AI-powered summaries using a transformer model, and delivers daily trend digests via email.

## Architecture

```
├── run.py                      # CLI entry point
├── .env.example                # Environment variable template
├── requirements.txt
└── src/
    ├── config.py               # Centralized configuration (env-based)
    ├── scraper/
    │   ├── hackernews.py       # Hacker News API client
    │   ├── parser.py           # Raw hit parsing & normalization
    │   └── filters.py          # Deduplication, sorting, filtering
    ├── summarizer/
    │   ├── model.py            # Transformer model loading
    │   ├── grouper.py          # Group results by SaaS tool
    │   ├── formatter.py        # Input/output text formatting
    │   └── processor.py        # Orchestrates the summarization pipeline
    ├── email/
    │   ├── composer.py         # MIME message construction
    │   ├── sender.py           # SMTP connection & delivery
    │   └── templates.py        # Plain-text & HTML email templates
    └── utils/
        ├── logger.py           # Logging configuration
        ├── validators.py       # Config & input validation
        └── date_utils.py       # Date formatting helpers
```

## Setup

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file from the template:
   ```bash
   cp .env.example .env
   ```
4. Fill in your SMTP credentials and recipient list in `.env`

## Usage

Full pipeline (scrape + summarize + email):
```bash
python run.py
```

Dry run (scrape + summarize, print to console):
```bash
python run.py --dry-run
```

Override scraping depth:
```bash
python run.py --max-pages 5
```

## How It Works

1. **Scraping** - Queries the Hacker News Algolia API for posts mentioning popular SaaS tools
2. **Summarization** - Groups results by tool and generates concise summaries using `distilbart-cnn-12-6`
3. **Email Delivery** - Composes and sends HTML/plain-text emails via SMTP to configured recipients

## Configuration

All configuration is managed through environment variables (see `.env.example`):

| Variable | Description |
|---|---|
| `SMTP_HOST` | SMTP server hostname |
| `SMTP_PORT` | SMTP server port |
| `SENDER_EMAIL` | Sender email address |
| `SENDER_PASSWORD` | Sender email app password |
| `RECIPIENTS` | Comma-separated recipient emails |
