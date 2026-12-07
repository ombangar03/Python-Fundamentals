
import logging

logging.basicConfig(
    filename="practices.log",
    format="%(asctime)s - %(levelname)s - %(message)s"
)

#example
# try:
#     result = 10 / 0
# except ZeroDivisionError:
#     logging.exception("Calculation failed")

# Important
# logging.exception() should be called inside an except block.
#  It logs the message along with the exception traceback.


# Your exercise
# Write a program that:
# 1. Tries to convert "abc" into an integer using int().
# 2. Catches the ValueError.
# 3. Uses logging.exception() to log "Unable to convert value".

try:
    number = int("abc")
except ValueError:
    logging.exception("Unable to convert value")