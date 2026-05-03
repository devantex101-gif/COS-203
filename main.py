from input_module import get_student_data
from logic_module import calculate_grade
from output_module import display_result


def main():
    name, score = get_student_data()

    if name is None or score is None:
        print("Please restart the program and try again.")
        return

    grade = calculate_grade(score)
    display_result(name, score, grade)


if __name__ == "__main__":
    main()
