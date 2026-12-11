
import json

from src.tools.scheme_assessment import assess_scheme


# Load demonstration criteria
with open("data/scheme_criteria.json", "r", encoding="utf-8") as file:
    schemes = json.load(file)

scheme_criteria = schemes[0]


# Example user profile
user_profile = {
    "annual_income": 200000,
    "education_level": "Undergraduate",
    "state": "Telangana"
}


question = (
    "What are the eligibility conditions for this "
    "post-matric scholarship?"
)


result = assess_scheme(
    user_question=question,
    user_profile=user_profile,
    scheme_criteria=scheme_criteria
)


print("\nSCHEMESAATHI ASSESSMENT")
print("=======================")

print("Overall status:", result["status"])

if result["eligibility"]:
    print("\nEligibility result:")
    print(result["eligibility"])

print("\nSources:")
for source in result["sources"]:
    print(source)
