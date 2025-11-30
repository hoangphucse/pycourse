# app/core/logging.py

import logging
from logging.handlers import RotatingFileHandler
import os


def setup_logging():
    """
    Sets up the application-wide logging configuration.

    Logs INFO level and above to both console and a rotating file.
    """

    # 1. Define Paths and Settings
    # Path is relative to the project root where you run the server (e.g., from the same directory as 'app' folder)
    LOG_FOLDER = "logs"
    LOG_FILE = os.path.join(LOG_FOLDER, "app.log")

    # Create the logs directory if it doesn't exist
    os.makedirs(LOG_FOLDER, exist_ok=True)

    # 2. Get the root logger
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)  # Set the minimum level to capture

    # Check if handlers already exist to prevent adding duplicates if setup is called multiple times
    if not logger.handlers:

        # 3. Define the Formatter
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        # 4. Console Handler (StreamHandler)
        stream_handler = logging.StreamHandler()
        stream_handler.setFormatter(formatter)
        logger.addHandler(stream_handler)

        # 5. File Handler (RotatingFileHandler)
        # Keeps 5 backup files, each up to 10MB
        file_handler = RotatingFileHandler(
            LOG_FILE, maxBytes=10 * 1024 * 1024, backupCount=5  # 10 Megabytes
        )
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    # Note: For third-party libraries (like uvicorn/fastapi), you might
    # need to adjust their log levels, but the root logger configuration
    # above handles most of your application code.
