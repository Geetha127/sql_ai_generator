def generate_sql(question):
    question = question.lower()

    if "employee" in question and "all" in question:
        return "SELECT * FROM employees;"

    elif "department" in question and "all" in question:
        return "SELECT * FROM departments;"

    elif "count" in question and "employee" in question:
        return "SELECT COUNT(*) FROM employees;"

    elif "highest salary" in question or "max salary" in question:
        return "SELECT MAX(salary) FROM employees;"

    elif "average salary" in question:
        return "SELECT AVG(salary) FROM employees;"

    elif "hr" in question:
        return "SELECT * FROM employees WHERE department = 'HR';"

    elif "it" in question:
        return "SELECT * FROM employees WHERE department = 'IT';"

    elif "salary greater than" in question:
        return "SELECT * FROM employees WHERE salary > 50000;"

    else:
        return "SELECT * FROM employees;"