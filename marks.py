PASS_MARK = 35


def calculate_total(marks):
    return sum(marks)


def calculate_percentage(marks):
    return sum(marks) / len(marks)


def get_result_status(marks):
    for m in marks:
        if m < PASS_MARK:
            return "Fail"
    return "Pass"


if __name__ == "__main__":
    name = input("Student name: ")
    marks = []
    for i in range(1, 6):
        marks.append(float(input(f"Enter marks for subject {i}: ")))

    total = calculate_total(marks)
    percentage = calculate_percentage(marks)
    status = get_result_status(marks)

    print("\n--- Result Summary ---")
    print("Student Name:", name)
    print("Marks:", marks)
    print("Total Marks:", total)
    print("Percentage:", percentage)
    print("Result:", status)