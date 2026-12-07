"""Logging with timestamps and formatting
When working on backend applications, 
it's useful to know when a message was recorded and which level it belongs to."""

import logging

logging.basicConfig(
    filename = "practices.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Understanding the format
# Format	Meaning
# %(asctime)s	Date and time
# %(levelname)s	Logging level
# %(message)s	Your log message

logging.info("Employee service started")
logging.warning("Employee record missing")
logging.error("Failed to fetch employee")

