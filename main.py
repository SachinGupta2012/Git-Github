import argparse
import logging
import sys
from utils.logger import setup_logger

# AUTH
from auth.auth_service import register, login, logout, verify_session

from services.data_service import process_data, update_employee, delete_employee

from services.salary_service import (
    save_salary_json, load_salary_json,
    transform_salary, append_salary_csv
)

from services.analytics_service import (
    filter_kpi_by_status,
    high_performance_kpis,
    low_performance_kpis,
    average_kpi_progress,
    average_net_salary,
    highest_salary,
    lowest_salary
)

from validators.salary_validator import validate_salary

SALARY_FILE = "data/salary_dataset.csv"


# -------- AUTH MENU -------- #

def authenticate():
    while True:
        print("\n1. Register")
        print("2. Login")
        print("3. Logout")

        choice = input("Choose option: ")

        if choice == "1":
            register()

        elif choice == "2":
            if login():
                return True

        elif choice == "3":
            logout()

        else:
            print("Invalid choice")


# -------- INSERT -------- #

def insert_command(args):
    emp_data = {
        "first_name": args.first_name,
        "last_name": args.last_name,
        "gender": args.gender,
        "department": args.department,
        "role": args.role,
        "employment_type": args.employment_type,
        "status": args.status,
        "email": args.email,
        "location": args.location,
        "join_date": args.join_date,
        "basic_salary": args.basic_salary
    }

    kpi_data = {
        "kpi_name": args.kpi_name,
        "assignment_status": args.assignment_status,
        "review_frequency": args.review_frequency,
        "achieved_value": args.achieved_value,
        "progress_percent": args.progress_percent
    }

    process_data(emp_data, kpi_data)


# -------- SALARY -------- #

def salary_command(args):
    data = {
        "employee_id": args.employee_id,
        "basic_salary": args.basic_salary
    }

    save_salary_json(data)
    data = load_salary_json()

    valid, msg = validate_salary(data)
    if not valid:
        logging.error(msg)
        return

    data = transform_salary(data)
    append_salary_csv(data)

    print("\n--- Salary Analytics ---")
    print("Average:", average_net_salary(SALARY_FILE))

    top = highest_salary(SALARY_FILE)
    if top:
        print("Top:", top["employee_id"], top["net_salary"])

    low = lowest_salary(SALARY_FILE)
    if low:
        print("Lowest:", low["employee_id"], low["net_salary"])


# -------- KPI -------- #

def kpi_command(args):
    print("\n--- KPI Analytics ---")
    print("Active:", len(filter_kpi_by_status("Active")))
    print("Completed:", len(filter_kpi_by_status("Completed")))
    print("High:", len(high_performance_kpis()))
    print("Low:", len(low_performance_kpis()))
    print("Average:", average_kpi_progress())


# -------- MAIN -------- #

def main():
    setup_logger()

    # 🔹 CASE 1: No command → show auth menu
    if len(sys.argv) == 1:
        authenticate()
        print("\nNo command provided.")
        print("Example commands:")
        print("python main.py kpi")
        print("python main.py insert --first_name ...")
        return

    # 🔹 CASE 2: Command provided → check login
    if not verify_session():
        print("⚠️ Please login first")
        authenticate()

    # -------- CLI -------- #
    parser = argparse.ArgumentParser(description="Employee System CLI")
    subparsers = parser.add_subparsers(dest="command")

    # INSERT
    insert = subparsers.add_parser("insert")
    insert.add_argument("--first_name", required=True)
    insert.add_argument("--last_name", required=True)
    insert.add_argument("--gender", required=True)
    insert.add_argument("--department", required=True)
    insert.add_argument("--role", required=True)
    insert.add_argument("--employment_type", required=True)
    insert.add_argument("--status", required=True)
    insert.add_argument("--email", required=True)
    insert.add_argument("--location", required=True)
    insert.add_argument("--join_date", required=True)
    insert.add_argument("--basic_salary", required=True)

    insert.add_argument("--kpi_name", required=True)
    insert.add_argument("--assignment_status", required=True)
    insert.add_argument("--review_frequency", required=True)
    insert.add_argument("--achieved_value", required=True)
    insert.add_argument("--progress_percent", required=True)

    # SALARY
    salary = subparsers.add_parser("salary")
    salary.add_argument("--employee_id", required=True)
    salary.add_argument("--basic_salary", required=True)

    # KPI
    subparsers.add_parser("kpi")

    # UPDATE
    update = subparsers.add_parser("update")
    update.add_argument("--employee_id", required=True)

    # DELETE
    delete = subparsers.add_parser("delete")
    delete.add_argument("--employee_id", required=True)

    args = parser.parse_args()

    if args.command == "insert":
        insert_command(args)

    elif args.command == "salary":
        salary_command(args)

    elif args.command == "kpi":
        kpi_command(args)

    elif args.command == "update":
        update_employee(args.employee_id)

    elif args.command == "delete":
        delete_employee(args.employee_id)

    else:
        parser.print_help()
        print("Feature A logic")

        print("Feature B logic")


if __name__ == "__main__":
    main()