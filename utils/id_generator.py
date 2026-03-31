import csv
import os
import logging


def generate_employee_id(file_path):
    try:
        if not os.path.exists(file_path):
            return "EPS1001"

        existing_ids = set()
        max_id = 1000

        with open(file_path, "r") as f:
            reader = csv.DictReader(f)

            for row in reader:
                emp_id = row.get("employee_id")

                if emp_id in existing_ids:
                    raise Exception(f"Duplicate ID found: {emp_id}")

                existing_ids.add(emp_id)

                if emp_id.startswith("EPS"):
                    num = int(emp_id.replace("EPS", ""))
                    max_id = max(max_id, num)

        new_id = f"EPS{max_id + 1}"

        logging.info(f"Generated Employee ID: {new_id}")
        return new_id

    except Exception as e:
        logging.error(f"ID Generation Error: {e}")
        return None