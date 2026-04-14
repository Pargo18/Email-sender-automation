import os
from dataclasses import dataclass, field
from dotenv import load_dotenv


load_dotenv()


@dataclass
class ScraperConfig:
    base_url: str = "https://hn.algolia.com/api/v1/search"
    max_pages: int = 2
    tags: str = "story"


@dataclass
class SummarizerConfig:
    model_name: str = "sshleifer/distilbart-cnn-12-6"
    max_input_length: int = 2048
    max_summary_length: int = 200
    min_summary_length: int = 60
    max_titles_per_tool: int = 5
    device: int = -1


@dataclass
class EmailConfig:
    smtp_host: str = field(default_factory=lambda: os.getenv("SMTP_HOST", "smtp.gmail.com"))
    smtp_port: int = field(default_factory=lambda: int(os.getenv("SMTP_PORT", "587")))
    sender_email: str = field(default_factory=lambda: os.getenv("SENDER_EMAIL", ""))
    sender_password: str = field(default_factory=lambda: os.getenv("SENDER_PASSWORD", ""))
    recipients: list = field(default_factory=lambda: _parse_recipients())


def _parse_recipients() -> list:
    raw = os.getenv("RECIPIENTS", "")
    if not raw:
        return []
    return [r.strip() for r in raw.split(",") if r.strip()]


@dataclass
class AppConfig:
    scraper: ScraperConfig = field(default_factory=ScraperConfig)
    summarizer: SummarizerConfig = field(default_factory=SummarizerConfig)
    email: EmailConfig = field(default_factory=EmailConfig)


DEFAULT_SAAS_TOOLS = [
    "Notion", "Zapier", "Airtable", "Figma", "Slack", "Linear", "n8n",
    "ClickUp", "Asana", "Trello", "Webflow", "Calendly", "Superhuman",
    "Loom", "Softr", "Retool", "Framer", "Bubble", "Ghost", "Obsidian",
    "Basecamp", "Pitch", "Coda", "Jira", "Monday.com", "Freshdesk",
]


def load_config() -> AppConfig:
    return AppConfig()
