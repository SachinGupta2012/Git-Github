def get_employee_input():
    try:
        return {
            "first_name": input("First Name: "),
            "last_name": input("Last Name: "),
            "gender": input("Gender: "),
            "department": input("Department: "),
            "role": input("Role: "),
            "employment_type": input("Employment Type: "),
            "status": input("Status: "),
            "email": input("Email: "),
            "location": input("Location: "),
            "join_date": input("Join Date (DD-MM-YYYY): "),
            "basic_salary": input("Salary: ")
        }
    except Exception as e:
        print(e)
        return None