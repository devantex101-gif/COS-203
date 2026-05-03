def display_result(name, score, grade):
    print("\n=== Result ===")
    print(f"Student: {name}")
    print(f"Score  : {score}")

    if grade == "Pass":
        print("Status : Pass ")
    else:
        print("Status : Nothing For You!!! ")
