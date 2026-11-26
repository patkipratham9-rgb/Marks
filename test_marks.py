from marks import calculate_percentage, calculate_total, get_result_status


def test_total_and_percentage_pass():
    marks = [80, 75, 85, 70, 90]
    assert calculate_total(marks) == 400
    assert calculate_percentage(marks) == 80.0
    assert get_result_status(marks) == "Pass"


def test_fail_condition():
    marks = [80, 75, 30, 70, 90]
    assert calculate_total(marks) == 345
    assert calculate_percentage(marks) == 69.0
    assert get_result_status(marks) == "Fail"