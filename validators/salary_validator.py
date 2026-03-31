import logging

def validate_salary(data):
    try:
        if not data["employee_id"].startswith("EPS"):
            return False, "Invalid Employee ID"

        if not data["basic_salary"].isdigit():
            return False, "Salary must be numeric"

        return True, "Valid"

    except Exception as e:
        logging.error(f"Salary Validation Error: {e}")
        return False, str(e)