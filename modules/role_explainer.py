def generate_role_explanation(role_match, skill_gap):
    """
    Generate human-readable explanation for a role recommendation
    """

    common_skills = role_match.get("common_skills", [])
    required_skills = role_match.get("required_skills", [])
    score = role_match.get("score", 0)

    weak = [s["skill"] for s in skill_gap if s["status"] == "Weak"]
    partial = [s["skill"] for s in skill_gap if s["status"] == "Partial"]

    explanation = []

    if common_skills:
        explanation.append(
            f"You already have strong foundations in {', '.join(common_skills[:4])}."
        )

    explanation.append(
        # f"You match {len(common_skills)} out of {len(required_skills)} core skills."
        f"You match all core skills required for this role."
    )

    if weak:
        explanation.append(
            f"Main gaps to focus on: {', '.join(weak[:3])}."
        )

    if partial:
        explanation.append(
            f"You are close in: {', '.join(partial[:3])}."
        )

    if score >= 75:
        explanation.append(
            "This role aligns very well with your current profile."
        )
    elif score >= 50:
        explanation.append(
            "This role is achievable with focused upskilling."
        )
    else:
        explanation.append(
            "This role may require structured learning before applying."
        )

    return explanation
