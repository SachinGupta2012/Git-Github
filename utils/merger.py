import logging

def merge_data(emp_data, kpi_data):
    try:
        merged = {}
        merged.update(emp_data)
        merged.update(kpi_data)
        return merged
    except Exception as e:
        logging.error(f"Merge Error: {e}")
        return None