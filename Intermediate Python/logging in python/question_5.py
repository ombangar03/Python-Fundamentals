# Write a function called calculate_salary.

# It should:
# 1. Accept salary: int as a parameter.
# 2. Return salary + 5000.
# 3. Use type hints for the parameter and return value.
# 4. Log "Salary calculation started" using logging.info().
# 5. If the salary is negative, raise a ValueError with the message "Salary cannot be negative".
# 6. Catch the ValueError outside the function and log it using logging.exception().

import logging

logging.basicConfig(
    filename="practices.log",
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def calculate_salary(salary: int) -> int:
    logging.info("Salary calculation started")
    
    if salary < 0:
        raise ValueError("Salary cannot be negative")   
    
    return salary + 5000
    

try:
    result = calculate_salary(30000)
    print(result)

    result = calculate_salary(-10000)
    print(result)
    
except ValueError:
    logging.exception("Salary calculation failed")