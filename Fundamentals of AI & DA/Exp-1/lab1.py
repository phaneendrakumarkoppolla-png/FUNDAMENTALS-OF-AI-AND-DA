import csv
import json
import os
import requests
CSV_FILE = "students.csv"
SAMPLE_API_FILE = "supplementary.json"
OUTPUT_FILE = "combined_students.json"

API_URL = "https://jsonplaceholder.typicode.com/users/{}"

SUBJECTS = ["math", "science", "english", "chemistry"]

# 1. Read CSV File
def read_students(filename):

    students = []

    with open(filename, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(
            line for line in file if line.strip()
        )

        reader.fieldnames = [
            name.strip() for name in reader.fieldnames
        ]

        for row in reader:

            if not row or None in row:
                continue

            row = {
                key.strip(): value.strip()
                for key, value in row.items()
                if key is not None and value is not None
            }

            required = ["id", "name"] + SUBJECTS

            if not all(row.get(col) for col in required):
                continue

            student = {
                "id": int(row["id"]),
                "name": row["name"]
            }

            student["marks"] = {
                sub: int(row[sub]) for sub in SUBJECTS
            }

            students.append(student)

    return students


# 2. Calculate Total Marks
def calculate_total(marks):
    return sum(marks.values())


# 3. Calculate Percentage
def calculate_percentage(total, max_marks):
    return round(total / max_marks * 100, 2)


# 4. Assign Grade
def assign_grade(percentage):

    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


# 5. Process Students
def process_students(students):

    max_marks = len(SUBJECTS) * 100

    for s in students:

        s["total"] = calculate_total(s["marks"])

        s["percentage"] = calculate_percentage(
            s["total"], max_marks
        )

        s["grade"] = assign_grade(s["percentage"])

        s["result"] = (
            "Fail" if s["grade"] == "F" else "Pass"
        )

    return students


# 6. Load Sample JSON
def load_sample_data():

    with open(SAMPLE_API_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


# 7. Fetch API Data
def fetch_api_data(student_id, sample_data):

    try:

        response = requests.get(
            API_URL.format(student_id),
            timeout=5
        )

        response.raise_for_status()

        data = response.json()
        source = "API"

    except (requests.RequestException, ValueError):

        data = next(
            (u for u in sample_data if u["id"] == student_id),
            {}
        )

        source = "sample file"

    address = data.get("address", {}) or {}

    return {
        "email": data.get("email", "N/A"),
        "city": data.get("city", address.get("city", "N/A")),
        "data_source": source
    }


# 8. Combine Student and API Data
def combine_data(students):

    sample_data = []

    if os.path.exists(SAMPLE_API_FILE):
        sample_data = load_sample_data()

    for s in students:

        s["extra_info"] = fetch_api_data(
            s["id"], sample_data
        )

    return students


# 9. Save JSON Output
def save_json(data, filename):

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print("Data saved successfully!")


# 10. Main Function
def main():

    students = read_students(CSV_FILE)

    students = process_students(students)

    students = combine_data(students)

    save_json(students, OUTPUT_FILE)

    print(
        f"{'ID':<4}{'Name':<16}{'Total':<7}"
        f"{'%':<8}{'Grade':<7}{'Result':<8}{'City'}"
    )

    print("-" * 62)

    for s in students:

        print(
            f"{s['id']:<4}"
            f"{s['name']:<16}"
            f"{s['total']:<7}"
            f"{s['percentage']:<8}"
            f"{s['grade']:<7}"
            f"{s['result']:<8}"
            f"{s['extra_info']['city']}"
        )

    if students:

        topper = max(students, key=lambda s: s["total"])

        print(
            f"\nTopper: {topper['name']} "
            f"({topper['total']}/400)"
        )

        print(
            "Data source used:",
            students[0]["extra_info"]["data_source"]
        )

    else:
        print("\nNo student records found.")

    print(f"\nResult saved to '{OUTPUT_FILE}'")


# Program execution
if __name__ == "__main__":
    main()
