import logging
import os

from config import LOG_FILE_PATH


# Create logs directory if it doesn't exist
os.makedirs("logs", exist_ok=True)


logging.basicConfig(
    filename=LOG_FILE_PATH,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)


logger = logging.getLogger(__name__)