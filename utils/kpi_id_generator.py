import csv
import os
import logging


def generate_kpi_id(file_path):
    try:
        if not os.path.exists(file_path):
            return "KT-001"

        existing_ids = set()
        max_id = 0

        with open(file_path, "r") as f:
            reader = csv.DictReader(f)

            for row in reader:
                kpi_id = row.get("kpi_id")

                if not kpi_id:
                    continue

                if kpi_id in existing_ids:
                    raise Exception(f"Duplicate KPI ID: {kpi_id}")

                existing_ids.add(kpi_id)

                if kpi_id.startswith("KT-"):
                    num = int(kpi_id.replace("KT-", ""))
                    max_id = max(max_id, num)

        new_id = f"KT-{str(max_id + 1).zfill(3)}"

        logging.info(f"Generated KPI ID: {new_id}")
        return new_id

    except Exception as e:
        logging.error(f"KPI ID Error: {e}")
        return None