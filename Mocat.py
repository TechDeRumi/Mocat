def calculate_aggregate(matric, fsc, mdcat):
    matric_percent = (matric / 1100) * 100
    fsc_percent = (fsc / 1100) * 100
    mdcat_percent = (mdcat / 200) * 100
    aggregate = (matric_percent * 0.10) + (fsc_percent * 0.40) + (mdcat_percent * 0.50)
    return round(aggregate, 2)


def calculate_required_mdcat(matric, fsc, target_aggregate):
    matric_percent = (matric / 1100) * 100
    fsc_percent = (fsc / 1100) * 100
    partial = (matric_percent * 0.10) + (fsc_percent * 0.40)
    mdcat_percent_needed = (target_aggregate - partial) / 0.50
    mdcat_marks_needed = (mdcat_percent_needed / 100) * 200
    if mdcat_marks_needed < 0:
        mdcat_marks_needed = 0.0
    return round(mdcat_marks_needed, 2), round(partial, 2)


def input_int(prompt, min_value, max_value):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("❌ Please enter a valid number.")
            continue
        if min_value <= value <= max_value:
            return value
        print(f"❌ Enter a value between {min_value} and {max_value}.")


def get_yes_no(prompt):
    while True:
        choice = input(prompt).strip().lower()
        if choice in ("y", "n"):
            return choice
        print("❌ Please answer with 'y' or 'n'.")


def main():
    students = []

    try:
        n = int(input("How many students do you want to enter? "))
    except ValueError:
        print("❌ Please enter a valid number.")
        return

    if n <= 0:
        print("❌ The number of students must be greater than zero.")
        return

    for i in range(1, n + 1):
        print(f"\n📥 Enter details for Student #{i}")
        name = input("Name: ").strip()

        matric = input_int("Matric marks (out of 1100): ", 0, 1100)
        fsc = input_int("FSc marks (out of 1100): ", 0, 1100)

        choice = get_yes_no("Do you have MDCAT marks? (y/n): ")

        if choice == 'y':
            mdcat = input_int("MDCAT marks (out of 200): ", 0, 200)
            aggregate = calculate_aggregate(matric, fsc, mdcat)
            students.append({
                'name': name,
                'matric': matric,
                'fsc': fsc,
                'mdcat': mdcat,
                'aggregate': aggregate,
                'partial': None,
                'required_mdcat': None
            })
        else:
            target = 89  # KMU closing merit
            required_mdcat, partial = calculate_required_mdcat(matric, fsc, target)
            if required_mdcat > 200:
                required_mdcat = None
            students.append({
                'name': name,
                'matric': matric,
                'fsc': fsc,
                'mdcat': None,
                'aggregate': None,
                'partial': partial,
                'required_mdcat': required_mdcat
            })

    print("\n✅ Student Summary")
    for student in students:
        print("-" * 40)
        print(f"Name: {student['name']}")
        print(f"Matric: {student['matric']} / 1100")
        print(f"FSc: {student['fsc']} / 1100")
        if student['aggregate'] is not None:
            print(f"MDCAT: {student['mdcat']} / 200")
            print(f"Aggregate: {student['aggregate']}%")
        else:
            print(f"Partial aggregate (Matric + FSc): {student['partial']}%")
            if student['required_mdcat'] is None:
                print("Required MDCAT: Not possible to reach the target aggregate with 200 marks.")
            else:
                print(f"Required MDCAT marks for 89% aggregate: {student['required_mdcat']} / 200")


if __name__ == '__main__':
    main()
