import smtplib
from src.config import EmailConfig
from src.email.composer import compose_email
from src.utils.logger import get_logger
from src.utils.validators import validate_email_config

logger = get_logger(__name__)


def create_smtp_connection(config: EmailConfig) -> smtplib.SMTP:
    server = smtplib.SMTP(config.smtp_host, config.smtp_port)
    server.starttls()
    server.login(config.sender_email, config.sender_password)
    return server


def send_single_email(server: smtplib.SMTP, sender: str, recipient: str, summary: str) -> bool:
    try:
        msg = compose_email(sender, recipient, summary)
        server.send_message(msg)
        logger.info(f"Email sent to {recipient}")
        return True
    except Exception as e:
        logger.error(f"Failed to send to {recipient}: {e}")
        return False


def send_emails(summary_text: str, config: EmailConfig) -> dict:
    validate_email_config(config)

    results = {"sent": [], "failed": []}
    logger.info(f"Sending emails to {len(config.recipients)} recipients")

    with create_smtp_connection(config) as server:
        for recipient in config.recipients:
            success = send_single_email(server, config.sender_email, recipient, summary_text)
            if success:
                results["sent"].append(recipient)
            else:
                results["failed"].append(recipient)

    logger.info(f"Done: {len(results['sent'])} sent, {len(results['failed'])} failed")
    return results
