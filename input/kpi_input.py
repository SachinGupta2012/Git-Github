def get_kpi_input():
    try:
        return {
            "kpi_name": input("KPI Name: "),
            "assignment_status": input("Status: "),
            "review_frequency": input("Frequency: "),
            "achieved_value": input("Achieved Value: "),
            "progress_percent": input("Progress %: ")
        }
    except Exception as e:
        print(e)
        return None