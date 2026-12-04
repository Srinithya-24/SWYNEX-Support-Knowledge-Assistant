# Support Knowledge Assistant – SWYNEX AI Internship

## 1. Project Overview

This project focuses on defining support intents and test cases for a simulated Support Knowledge Assistant.

The system groups customer questions into predefined categories and determines whether to answer, route the request to support, or abstain.

## 2. Objectives

- Identify and group customer questions by intent.
- Define expected answers for each intent.
- Establish abstention rules for unsupported or restricted questions.
- Validate the assistant using different test cases.

## 3. Tools and Technologies

- Python
- Visual Studio Code
- CSV files
- JSON

## 4. Input Dataset

The supplied practice dataset contains 24 records and 5 fields:

- case_id
- intent
- question
- reference_answer
- expected_action

Three intents were identified:

1. Password reset
2. Billing question
3. Unknown request

## 5. Implementation

A Python-based rule-driven program was developed to:

- Read the supplied practice dataset.
- Create a separate working copy.
- Group questions by intent.
- Generate an intent matrix.
- Apply answer, route-to-support and abstention rules.
- Execute validation test cases.

## 6. Validation Results

Three test cases were executed.

| Test ID | Description | Result |
|---|---|---|
| T01 | Normal input | PASS |
| T02 | Empty question | PASS |
| T03 | Privacy constraint violation | PASS |

All three implemented test cases passed.

## 7. Assumptions and Limitations

- The dataset contains fictional practice information.
- The assistant uses predefined rules rather than a trained machine-learning model.
- Only the three supplied intents are covered.
- Unknown or unsupported requests are handled through abstention.
- The system does not access real customer accounts or production systems.
- Additional intents require additional reference data and rules.

## 8. Project Outputs

- intent-matrix.csv
- validation-results.csv
- practice-data-working.csv

## 9. Conclusion

The project successfully demonstrates support intent identification, expected answer definition, abstention handling and validation using a simulated dataset.

All three implemented validation cases produced their expected results.