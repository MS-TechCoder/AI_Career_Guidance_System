def find_skill_gap(skills_present, skills_required):
    """
    Compare present skills with required skills
    """
    present = set([s.lower() for s in skills_present])
    required = set([s.lower() for s in skills_required])

    missing = required - present

    return sorted([skill.title() for skill in missing])
