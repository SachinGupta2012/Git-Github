import logging
import json
import csv
import os

CONFIG = "config/salary_config.json"
CSV = "data/salary_dataset.csv"


def save_salary_json(data):
    try:
        with open(CONFIG, "w") as f:
            json.dump(data, f, indent=4)
    except Exception as e:
        logging.error(e)


def load_salary_json():
    try:
        with open(CONFIG, "r") as f:
            return json.load(f)
    except:
        return None


def transform_salary(data):
    try:
        basic = float(data["basic_salary"])

        data.update({
            "house_rent_allowance": round(basic * 0.4),
            "special_allowance": round(basic * 0.2),
            "provident_fund": round(basic * 0.12),
            "tds": round(basic * 0.1),
            "professional_tax": 2400,
            "gross_salary": round(basic * 1.6),
            "employee_state_insurance": 0,
            "net_salary": round(basic * 1.6 - (basic * 0.12 + basic * 0.1 + 2400))
        })

        logging.info(f"Salary calculated for {data['employee_id']}")
        return data

    except Exception as e:
        logging.error(e)
        return None


def append_salary_csv(data):
    try:
        file_exists = os.path.exists(CSV)

        with open(CSV, "a", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=data.keys())

            if not file_exists:
                writer.writeheader()

            writer.writerow(data)

        logging.info("Salary saved to CSV")

    except Exception as e:
        logging.error(e)