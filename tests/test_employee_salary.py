from src.employee_salary import average_salary


def test_calculates_average_salary():
    assert average_salary([50000, 70000, 90000]) == 70000


def test_ignores_blank_salary():
    assert average_salary([50000, None, 70000]) == 60000


def test_returns_zero_when_list_is_empty():
    assert average_salary([]) == 0