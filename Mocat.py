def calculate_aggregate(matric, fsc, mdcat): matric_percent = (matric / 1100) * 100 fsc_percent = (fsc / 1100) * 100 mdcat_percent = (mdcat / 200) * 100 aggregate = (matric_percent * 0.10) + (fsc_percent * 0.40) + (mdcat_percent * 0.50) return round(aggregate, 2)

def calculate_required_mdcat(matric, fsc, target_aggregate): matric_percent = (matric / 1100) * 100 fsc_percent = (fsc / 1100) * 100 partial = (matric_percent * 0.10) + (fsc_percent * 0.40) mdcat_percent_needed = (target_aggregate - partial) / 0.50 mdcat_marks_needed = (mdcat_percent_needed / 100) * 200 return round(mdcat_marks_needed, 2), round(partial, 2)

students = []

try: n = int(input("How many students do you want to enter? ")) except ValueError: print("❌ Please enter a valid number.") exit()

for i in range(1, n + 1): print(f"\n📥 Enter details for Student #{i}") name = input("Name: ")

while True:
    try:
        matric = int(input("Matric marks (out of 1100): "))
        fsc = int(input("FSc marks (out of 1100): "))
        if 0 <= matric <= 1100 and 0 <= fsc <= 1100:
            break
        else:
            print("❌ Invalid marks! Please enter values between 0 and 1100.")
    except ValueError:
        print("❌ Please enter valid numeric marks.")

choice = input("Do you have MDCAT marks? (y/n): ").strip().lower()

if choice == 'y':
    while True:
        try:
            mdcat = int(input("MDCAT marks (out of 200): "))
            if 0 <= mdcat <= 200:
                break
            else:
                print("❌ Enter valid MDCAT marks between 0 and 200.")
        except ValueError:
            print("❌ Please enter a numeric value.")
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
    students.append({
        'name': name,
        'matric': matric,
        'fsc': fsc,
        'mdcat': None,
        'aggregate': None,
        'partial': partial,
        'required_mdcat': required_mdcat
    })