import re
import logging


def validate_all(data):
    try:
        errors = []

        # -------- EMPLOYEE -------- #

        if not data.get("first_name") or not data["first_name"].isalpha():
            errors.append("Invalid first name")

        if not data.get("last_name") or not data["last_name"].isalpha():
            errors.append("Invalid last name")

        if data.get("gender") not in ["Male", "Female", "Other"]:
            errors.append("Invalid gender")

        if not data.get("department") or not data["department"].isalpha():
            errors.append("Invalid department")

        if not data.get("role"):
            errors.append("Role cannot be empty")

        if data.get("employment_type") not in ["Full-Time", "Part-Time", "Contract"]:
            errors.append("Invalid employment type")

        if data.get("status") not in ["Active", "Inactive", "On Leave"]:
            errors.append("Invalid status")

        # -------- EMAIL -------- #

        email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if not data.get("email") or not re.match(email_pattern, data["email"]):
            errors.append("Invalid email format")

        # -------- LOCATION -------- #

        if not data.get("location") or not data["location"].isalpha():
            errors.append("Invalid location")

        # -------- DATE -------- #

        date_pattern = r"^\d{2}-\d{2}-\d{4}$"
        if not data.get("join_date") or not re.match(date_pattern, data["join_date"]):
            errors.append("Invalid join date (DD-MM-YYYY)")

        # -------- SALARY -------- #

        if not data.get("basic_salary") or not str(data["basic_salary"]).isdigit():
            errors.append("Salary must be numeric")

        # -------- KPI -------- #

        if not data.get("kpi_id") or not data["kpi_id"].startswith("KT-"):
            errors.append("Invalid KPI ID")

        if not data.get("kpi_name"):
            errors.append("KPI name cannot be empty")

        if data.get("assignment_status") not in ["Active", "Completed", "On Hold"]:
            errors.append("Invalid assignment status")

        if data.get("review_frequency") not in ["Weekly", "Monthly", "Quarterly", "Sprint"]:
            errors.append("Invalid review frequency")

        # -------- NUMERIC KPI -------- #

        try:
            achieved = float(data.get("achieved_value", 0))
            if achieved < 0:
                errors.append("Achieved value cannot be negative")
        except:
            errors.append("Invalid achieved value")

        try:
            progress = float(data.get("progress_percent", 0))
            if progress < 0 or progress > 200:
                errors.append("Progress % must be between 0–200")
        except:
            errors.append("Invalid progress %")

        # -------- FINAL -------- #

        if errors:
            return False, errors

        return True, "Valid"

    except Exception as e:
        logging.error(f"Validation Error: {e}")
        return False, str(e)