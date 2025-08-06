# utils/logging_utils.py
import logging

def setup_logging():
    logging.basicConfig(
        filename="navivoice.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",  # Use hyphens, not em dashes
        encoding='utf-8'  # Optional but safe for Unicode characters
    )

def log_event(message):
    logging.info(message)
