def get_salary_input():
    try:
        return {
            "employee_id": input("Employee ID: "),
            "basic_salary": input("Basic Salary: ")
        }
    except Exception as e:
        print(e)
        return None