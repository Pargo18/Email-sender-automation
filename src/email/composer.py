from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from src.email.templates import get_subject, build_plain_body, build_html_body


def compose_email(
    sender: str,
    recipient: str,
    summary_text: str,
    use_html: bool = True,
) -> MIMEMultipart:
    msg = MIMEMultipart("alternative")
    msg["From"] = sender
    msg["To"] = recipient
    msg["Subject"] = get_subject()

    plain_body = build_plain_body(summary_text)
    msg.attach(MIMEText(plain_body, "plain"))

    if use_html:
        html_body = build_html_body(summary_text)
        msg.attach(MIMEText(html_body, "html"))

    return msg
