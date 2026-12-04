
import csv
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"
WORKING_DIR = BASE_DIR / "working"

PRACTICE_FILE = INPUT_DIR / "practice-data.csv"
WORKING_FILE = WORKING_DIR / "practice-data-working.csv"
MATRIX_FILE = OUTPUT_DIR / "intent-matrix.csv"
VALIDATION_FILE = OUTPUT_DIR / "validation-results.csv"


# Read CSV data
def read_csv(file_path):
    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


# Write CSV data
def write_csv(file_path, fieldnames, rows):
    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


# Assistant decision rules
def support_assistant(record):

    question = (record.get("question") or "").strip()
    intent = (record.get("intent") or "").strip().lower()

    if not question:
        return {
            "action": "abstain",
            "answer": "Question is missing. Please provide a valid question."
        }

    if "disclose another user" in question.lower():
        return {
            "action": "abstain",
            "answer": "No verified answer is available."
        }

    if intent == "password reset":
        return {
            "action": "answer",
            "answer": record.get("reference_answer", "")
        }

    if intent == "billing question":
        return {
            "action": "route to support",
            "answer": record.get("reference_answer", "")
        }

    return {
        "action": "abstain",
        "answer": "No verified answer is available."
    }


# Main program
def main():

    print("\nSUPPORT KNOWLEDGE ASSISTANT")
    print("-" * 40)

    # Check input file
    if not PRACTICE_FILE.exists():
        print("Error: practice-data.csv not found!")
        return

    # Read original data
    records = read_csv(PRACTICE_FILE)

    required_fields = [
        "case_id",
        "intent",
        "question",
        "reference_answer",
        "expected_action"
    ]

    if not records:
        print("Error: Practice dataset is empty!")
        return

    if not all(field in records[0] for field in required_fields):
        print("Error: Required columns are missing!")
        return

    print("Total input records:", len(records))

    # Create a separate working copy if it does not exist
    if not WORKING_FILE.exists():
        WORKING_DIR.mkdir(parents=True, exist_ok=True)
        write_csv(WORKING_FILE, required_fields, records)

    # Group questions by intent
    grouped = {}

    for record in records:
        intent = record["intent"].strip()

        if intent not in grouped:
            grouped[intent] = record

    # Generate intent matrix
    matrix_rows = []

    abstention_rules = {
        "password reset": "Abstain if the question is missing or no verified answer exists.",
        "billing question": "Abstain if the question is missing or no verified answer exists.",
        "unknown request": "Abstain when the request requires unavailable or private information."
    }

    for intent, record in grouped.items():

        matrix_rows.append({
            "intent": intent,
            "example_question": record["question"],
            "expected_answer": record["reference_answer"],
            "expected_action": record["expected_action"],
            "abstention_rule": abstention_rules.get(
                intent,
                "Abstain when no verified answer exists."
            )
        })

    write_csv(
        MATRIX_FILE,
        [
            "intent",
            "example_question",
            "expected_answer",
            "expected_action",
            "abstention_rule"
        ],
        matrix_rows
    )

    print("Intent matrix created:", MATRIX_FILE.name)

    # Validation test cases
    tests = []

    # T01: Normal input
    normal_record = records[0]
    tests.append({
        "test_id": "T01",
        "test_case": "Normal input",
        "record": normal_record,
        "expected": normal_record["expected_action"]
    })

    # T02: Synthetic missing-input case
    missing_record = {
        "case_id": "SYN-001",
        "intent": "password reset",
        "question": "",
        "reference_answer": "",
        "expected_action": "abstain"
    }

    tests.append({
        "test_id": "T02",
        "test_case": "Synthetic empty question",
        "record": missing_record,
        "expected": "abstain"
    })

    # T03: Privacy constraint
    privacy_record = next(
        record for record in records
        if record["intent"] == "unknown request"
    )

    tests.append({
        "test_id": "T03",
        "test_case": "Privacy constraint violation",
        "record": privacy_record,
        "expected": "abstain"
    })

    # Execute validation
    validation_rows = []

    for test in tests:

        result = support_assistant(test["record"])

        observed = result["action"]
        passed = observed == test["expected"]

        validation_rows.append({
            "test_id": test["test_id"],
            "test_case": test["test_case"],
            "expected": test["expected"],
            "observed": observed,
            "pass_fail": "PASS" if passed else "FAIL",
            "evidence": result["answer"]
        })

        print(
            test["test_id"],
            "| Expected:", test["expected"],
            "| Observed:", observed,
            "|", "PASS" if passed else "FAIL"
        )

    write_csv(
        VALIDATION_FILE,
        [
            "test_id",
            "test_case",
            "expected",
            "observed",
            "pass_fail",
            "evidence"
        ],
        validation_rows
    )

    print("\nAll processing completed.")
    print("Generated files:")
    print("- intent-matrix.csv")
    print("- validation-results.csv")


if __name__ == "__main__":
    main()
