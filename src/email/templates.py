from datetime import datetime


def get_subject(date: datetime | None = None) -> str:
    if date is None:
        date = datetime.today()
    return f"SaaS Trend Summary - {date.strftime('%Y-%m-%d')}"


def build_plain_body(summary_text: str) -> str:
    header = "=== Daily SaaS Trend Summary ===\n\n"
    footer = "\n\n---\nGenerated automatically by Email Sender Automation."
    return header + summary_text + footer


def build_html_body(summary_text: str) -> str:
    escaped = summary_text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    paragraphs = escaped.split("\n\n")
    html_parts = [f"<p>{p.replace(chr(10), '<br>')}</p>" for p in paragraphs]

    return f"""<html>
<body style="font-family: Arial, sans-serif; max-width: 600px; margin: auto;">
    <h2>Daily SaaS Trend Summary</h2>
    {''.join(html_parts)}
    <hr>
    <p style="font-size: 12px; color: #888;">
        Generated automatically by Email Sender Automation.
    </p>
</body>
</html>"""
