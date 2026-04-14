import os
from transformers import pipeline
from src.config import SummarizerConfig
from src.utils.logger import get_logger

logger = get_logger(__name__)


def load_summarization_model(config: SummarizerConfig):
    os.environ["TRANSFORMERS_BACKEND"] = "pt"
    logger.info(f"Loading model: {config.model_name}")
    summarizer = pipeline(
        "summarization",
        model=config.model_name,
        device=config.device,
    )
    logger.info("Model loaded successfully")
    return summarizer
