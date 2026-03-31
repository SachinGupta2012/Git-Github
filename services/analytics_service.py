import csv
import logging

KPI_FILE = "data/EPS_Dataset.csv"
SALARY_FILE = "data/salary_dataset.csv"


# -------- KPI ANALYTICS -------- #

def filter_kpi_by_status(status):
    try:
        result = []
        with open(KPI_FILE, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row["assignment_status"].lower() == status.lower():
                    result.append(row)

        return result

    except Exception as e:
        logging.error(f"KPI Status Filter Error: {e}")
        return []


def high_performance_kpis(threshold=100):
    try:
        result = []
        with open(KPI_FILE, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if float(row["progress_percent"]) > threshold:
                    result.append(row)

        return result

    except Exception as e:
        logging.error(e)
        return []


def low_performance_kpis(threshold=50):
    try:
        result = []
        with open(KPI_FILE, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if float(row["progress_percent"]) < threshold:
                    result.append(row)

        return result

    except Exception as e:
        logging.error(e)
        return []


def average_kpi_progress():
    try:
        total = 0
        count = 0

        with open(KPI_FILE, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                total += float(row["progress_percent"])
                count += 1

        avg = total / count if count else 0
        logging.info(f"Average KPI Progress: {avg}")
        return avg

    except Exception as e:
        logging.error(e)
        return 0


# -------- SALARY ANALYTICS -------- #

def average_net_salary(file_path):
    try:
        total = 0
        count = 0

        with open(file_path, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                total += float(row["net_salary"])
                count += 1

        return total / count if count else 0

    except Exception as e:
        logging.error(e)
        return 0


def highest_salary(file_path):
    try:
        max_row = None
        max_salary = -1

        with open(file_path, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                sal = float(row["net_salary"])
                if sal > max_salary:
                    max_salary = sal
                    max_row = row

        return max_row

    except Exception as e:
        logging.error(e)
        return None


def lowest_salary(file_path):
    try:
        min_row = None
        min_salary = float("inf")

        with open(file_path, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                sal = float(row["net_salary"])
                if sal < min_salary:
                    min_salary = sal
                    min_row = row

        return min_row

    except Exception as e:
        logging.error(e)
        return None