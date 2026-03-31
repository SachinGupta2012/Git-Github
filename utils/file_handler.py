import json
import csv
import os
import logging
HEADERS = [
    "employee_id",
    "first_name",
    "last_name",
    "gender",
    "department",
    "role",
    "employment_type",
    "status",
    "email",
    "location",
    "join_date",
    "basic_salary",
    "kpi_id",
    "kpi_name",
    "assigned_by",
    "assignment_status",
    "review_frequency",
    "achieved_value",
    "progress_percent"
]

def load_json(path):
    try:
        if not os.path.exists(path):
            return {}
        with open(path, "r") as f:
            return json.load(f)
    except Exception as e:
        logging.error(f"Load JSON Error: {e}")
        return {}


def save_json(path, data):
    try:
        with open(path, "w") as f:
            json.dump(data, f, indent=4)
    except Exception as e:
        logging.error(f"Save JSON Error: {e}")


def append_csv(path, data):
    try:
        file_exists = os.path.exists(path)

        with open(path, "a", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=HEADERS)

            if not file_exists:
                writer.writeheader()

            writer.writerow(data)

    except Exception as e:
        logging.error(f"CSV Error: {e}")