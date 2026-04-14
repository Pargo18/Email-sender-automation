from src.config import EmailConfig


class ConfigError(Exception):
    pass


def validate_email_config(config: EmailConfig) -> None:
    if not config.sender_email:
        raise ConfigError("SENDER_EMAIL environment variable is not set")
    if not config.sender_password:
        raise ConfigError("SENDER_PASSWORD environment variable is not set")
    if not config.recipients:
        raise ConfigError("RECIPIENTS environment variable is not set or empty")


def validate_keywords(keywords: list[str]) -> None:
    if not keywords:
        raise ConfigError("No keywords provided for scraping")
