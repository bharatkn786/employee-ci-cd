import csv


def average_salary(salaries):
    total = 0.0
    count = 0

    for salary in salaries:
        if salary is not None and str(salary).strip() != "":
            total += float(salary)
            count += 1

    if count == 0:
        return 0.0

    return total / count


def average_salary_from_csv(file_path):
    with open(file_path, newline="", encoding="utf-8") as file:
        rows = csv.DictReader(file)
        salaries = [row["salary"] for row in rows]

    return average_salary(salaries)


if __name__ == "__main__":
    result = average_salary_from_csv("data/employees.csv")
    print(f"Average salary: {result:.2f}")