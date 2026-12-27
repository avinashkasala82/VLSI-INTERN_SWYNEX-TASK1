Muimport csv
import os

FILE_NAME = "validation-template.csv"

REQUIRED_COLUMNS = [
    "test_id",
    "inputs",
    "expected_output",
    "actual_output"
]

def validate_csv():
    if not os.path.exists(FILE_NAME):
        print("ERROR: CSV file not found!")
        return

    passed = 0
    failed = 0

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            print("ERROR: CSV file is empty!")
            return

        missing = [
            col for col in REQUIRED_COLUMNS
            if col not in reader.fieldnames
        ]

        if missing:
            print("Missing columns:", missing)
            return

        for row in reader:
            test_id = row["test_id"]

            expected = row["expected_output"].strip()
            actual = row["actual_output"].strip()

            if expected == actual:
                print(f"{test_id}: PASS")
                passed += 1
            else:
                print(f"{test_id}: FAIL")
                failed += 1

    print("\nVALIDATION SUMMARY")
    print("------------------")
    print("Passed:", passed)
    print("Failed:", failed)
    print("Total:", passed + failed)

if __name__ == "__main__":
    validate_csv()
