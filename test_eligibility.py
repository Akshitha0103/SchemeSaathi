
from src.tools.eligibility import evaluate_eligibility

scheme_criteria = {
    "annual_income_max": 250000,
    "education_levels": [
        "Undergraduate",
        "Postgraduate"
    ],
    "eligible_states": [
        "Telangana",
        "All India"
    ]
}

user_profile = {
    "annual_income": 200000,
    "education_level": "Undergraduate",
    "state": "Telangana"
}

result = evaluate_eligibility(
    user_profile,
    scheme_criteria
)

print("ELIGIBILITY CHECK RESULT")
print("========================")

print("Status:", result["status"])

print("Matched:", result["matched_conditions"])

print("Failed:", result["failed_conditions"])

print("Missing:", result["missing_information"])
