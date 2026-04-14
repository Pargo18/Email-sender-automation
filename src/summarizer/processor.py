import pandas as pd
from src.config import SummarizerConfig
from src.summarizer.model import load_summarization_model
from src.summarizer.grouper import group_titles_by_tool
from src.summarizer.formatter import format_input_text, format_summary_output
from src.utils.logger import get_logger

logger = get_logger(__name__)


def summarize_single_tool(tool: str, titles: list[str], summarizer, config: SummarizerConfig) -> str:
    input_text = format_input_text(tool, titles, config)
    try:
        result = summarizer(
            input_text,
            max_length=config.max_summary_length,
            min_length=config.min_summary_length,
            do_sample=False,
        )
        return result[0]["summary_text"]
    except Exception as e:
        logger.error(f"Error summarizing {tool}: {e}")
        return f"[Error summarizing {tool}: {e}]"


def summarize_dataframe(df: pd.DataFrame, config: SummarizerConfig) -> str:
    if df.empty:
        return "No relevant Hacker News posts found."

    grouped = group_titles_by_tool(df)
    summarizer = load_summarization_model(config)

    summaries = []
    for tool, titles in grouped.items():
        logger.info(f"Summarizing {tool} ({len(titles)} titles)")
        summary_text = summarize_single_tool(tool, titles, summarizer, config)
        summaries.append(format_summary_output(tool, summary_text))

    return "\n".join(summaries)
