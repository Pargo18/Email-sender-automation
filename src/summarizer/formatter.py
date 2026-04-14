from src.config import SummarizerConfig


def format_input_text(tool: str, titles: list[str], config: SummarizerConfig) -> str:
    truncated = titles[:config.max_titles_per_tool]
    text = f"The following Hacker News posts mention {tool}:\n"
    text += "\n".join(f"- {t}" for t in truncated)
    text += "\nWrite a paragraph summarizing the above."

    if len(text) > config.max_input_length:
        text = text[:config.max_input_length]

    return text


def format_summary_output(tool: str, summary: str) -> str:
    return f"🔹 {tool}:\n{summary}\n"
