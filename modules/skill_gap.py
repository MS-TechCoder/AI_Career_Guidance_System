# def find_skill_gap(skills_present, skills_required):
#     """
#     Compare present skills with required skills
#     """
#     present = set([s.lower() for s in skills_present])
#     required = set([s.lower() for s in skills_required])

#     missing = required - present

#     return sorted([skill.title() for skill in missing])


# new code
from modules.semantic_matcher import semantic_similarity


def find_skill_gap(skills_present, skills_required):
    """
    Compare present skills with required skills
    (Semantic + rule-based)
    """

    present = [s.lower() for s in skills_present]
    required = [s.lower() for s in skills_required]

    skill_gap_report = []

    for skill in required:
        similarity = semantic_similarity(present, [skill])

        # Phase 3.5 semantic thresholds
        if similarity >= 0.75:
            status = "Strong"
        elif similarity >= 0.45:
            status = "Partial"
        else:
            status = "Weak"

        # Only consider real gaps
        if status != "Strong":
            skill_gap_report.append({
                "skill": skill.title(),
                "similarity": round(similarity, 2),
                "status": status
            })

    # Priority sorting: Weak first, then Partial
    priority_order = {"Weak": 1, "Partial": 2}
    skill_gap_report.sort(key=lambda x: priority_order[x["status"]])

    return skill_gap_report
