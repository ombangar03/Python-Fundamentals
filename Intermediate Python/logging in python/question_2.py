# Logging to a file
# In real backend applications, we often save logs to a file
#  instead of displaying them only in the terminal.


# import logging

# logging.basicConfig(
#     filename="app.log",
#     level=logging.INFO
# )

# logging.info("Application started")
# logging.error("Something went wrong")

"""
mportant: basicConfig() normally configures logging only once per Python process. 
If you have already configured logging earlier in the same running program, a later call may not change the configuration unless you use force=True
"""

# Your exercise
# Write a program that:
# - Configures logging to save messages in practice.log.
# - Sets the level to INFO.
# - Logs "Python learning started" as an info message.
# - Logs "Practice task failed" as an error message.
import logging

logging.basicConfig(
    filename="practice.log",
    level=logging.INFO
)

logging.info("Python learning started.")
logging.error("Practice task failed.")