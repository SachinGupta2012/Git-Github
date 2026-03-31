import csv
import logging

from utils.file_handler import save_json, load_json, append_csv
from utils.id_generator import generate_employee_id
from utils.merger import merge_data
from validators.combined_validator import validate_all
import csv
import os
import logging
from utils.kpi_id_generator import generate_kpi_id
                 

CSV_PATH = "data/EPS_Dataset.csv"
CONFIG = "config/temp_data.json"


# -------- INSERT -------- #

def process_data(emp_data, kpi_data):
    try:
        emp_id = generate_employee_id(CSV_PATH)
        kpi_id = generate_kpi_id(CSV_PATH)

        if not emp_id or not kpi_id:
            logging.error("ID generation failed")
            return

        emp_data["employee_id"] = emp_id

        kpi_data["kpi_id"] = kpi_id
        kpi_data["assigned_by"] = emp_id

        merged = merge_data(emp_data, kpi_data)

        save_json(CONFIG, merged)
        data = load_json(CONFIG)

        valid, msg = validate_all(data)

        if not valid:
            logging.error(f"Validation failed: {msg}")
            return

        append_csv(CSV_PATH, data)

        logging.info("Employee + KPI inserted successfully")

    except Exception as e:
        logging.error(f"Insert Error: {e}")


# -------- UPDATE -------- #

def update_employee(employee_id):
    try:
        rows = []
        found = False

        with open(CSV_PATH, "r") as f:
            reader = csv.DictReader(f)
            headers = reader.fieldnames

            for row in reader:
                if row["employee_id"] == employee_id:
                    found = True
                    logging.info(f"Updating employee {employee_id}")

                    print("\nPress ENTER to keep old value\n")

                    for field in headers:
                        if field == "employee_id":
                            continue  # do not change ID

                        old_value = row[field]
                        new_value = input(f"{field} ({old_value}): ")

                        if new_value:
                            row[field] = new_value

                rows.append(row)

        if not found:
            print("Employee not found")
            return

        with open(CSV_PATH, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            writer.writerows(rows)

        logging.info("Employee updated successfully")

    except Exception as e:
        logging.error(f"Update Error: {e}")


# -------- DELETE -------- #

def delete_employee(employee_id):
    try:
        rows = []
        found = False

        with open(CSV_PATH, "r") as f:
            reader = csv.DictReader(f)
            headers = reader.fieldnames

            for row in reader:
                if row["employee_id"] == employee_id:
                    found = True
                    logging.info(f"Deleting employee {employee_id}")
                    continue  # skip row

                rows.append(row)

        if not found:
            print("Employee not found")
            return

        with open(CSV_PATH, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            writer.writerows(rows)

        logging.info("Employee deleted successfully")

    except Exception as e:
        logging.error(f"Delete Error: {e}")