
def evaluate_eligibility(user_profile, scheme_criteria):

    failed_conditions = []
    missing_information = []
    matched_conditions = []

    # 1. Check annual family income
    income_limit = scheme_criteria.get("annual_income_max")

    if income_limit is not None:

        user_income = user_profile.get("annual_income")

        if user_income is None:
            missing_information.append(
                "Annual family income"
            )

        elif user_income <= income_limit:
            matched_conditions.append(
                "Annual family income is within the stated limit"
            )

        else:
            failed_conditions.append(
                "Annual family income exceeds the stated limit"
            )

    # 2. Check education level
    education_levels = scheme_criteria.get("education_levels")

    if education_levels:

        user_education = user_profile.get("education_level")

        if not user_education:
            missing_information.append(
                "Education level"
            )

        elif user_education.casefold() in [
            level.casefold() for level in education_levels
        ]:
            matched_conditions.append(
                "Education level matches"
            )

        else:
            failed_conditions.append(
                "Education level does not match"
            )

    # 3. Check state
    eligible_states = scheme_criteria.get("eligible_states")

    if eligible_states:

        user_state = user_profile.get("state")

        if not user_state:
            missing_information.append(
                "State"
            )

        elif (
            "All India" in eligible_states
            or user_state.casefold() in [
                state.casefold() for state in eligible_states
            ]
        ):
            matched_conditions.append(
                "State requirement matches"
            )

        else:
            failed_conditions.append(
                "State requirement does not match"
            )

    # 4. Decide the result
    if failed_conditions:
        status = "does_not_match_all_criteria"

    elif missing_information:
        status = "needs_more_information"

    elif matched_conditions:
        status = "matches_known_criteria"

    else:
        status = "criteria_not_configured"

    return {
        "status": status,
        "matched_conditions": matched_conditions,
        "failed_conditions": failed_conditions,
        "missing_information": missing_information
    }
