def get_student_data():
    print("=== Student Information ===")

    name = input("What is your name? ").strip()

    try:
        score = float(input("Enter your score: "))
    except ValueError:
        print("Oops! That doesn't look like a valid number.")
        return None, None

    return name, score
