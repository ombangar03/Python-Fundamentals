# What is logging?
# Logging means recording information about what your program is doing.

# We can use print() for simple output, but in real applications,
# we usually use Python's built-in logging module.

import logging

# logging.warning("This is a warning message")

# WARNING	The level of the message
# root	The default logger name
# Message	The information you recorded

# Python has five commonly used logging levels.

"""DEBUG
Detailed information for debugging


INFO
Normal application activity


WARNING
Something unexpected happened


ERROR
An operation failed


CRITICAL
A serious failure"""

import logging

# logging.debug("Debugging information.")
# logging.info("Application started")
# logging.warning("disk space is getting low")
# logging.error("Unable to connect to database")
# logging.critical("Application cannot continue.")

# Why don't DEBUG and INFO show up?
# By default, Python's logging system displays messages from WARNING level and above.
# So DEBUG and INFO are hidden unless we configure logging

logging.basicConfig(level=logging.INFO)

# logging.debug("Debugging information")
# logging.info("Application started")
# logging.warning("This is a warning.")

logging.info("Application started")
logging.warning("Invalid user input")
logging.error("Database connection failed")