def calculate_readiness(skill_gap):
    """
    Calculate Career Readiness Score (0–100)

    Input:
    - skill_gap: list of dicts
      Each dict must contain:
        {
            "skill": str,
            "status": "Weak" | "Partial" | "Strong",
            "similarity": float
        }

    Output:
    {
        "score": int,
        "summary": str,
        "details": dict
    }
    """

    if not skill_gap:
        return {
            "score": 100,
            "summary": "You are fully ready for this role.",
            "details": {}
        }

    # Severity weights
    severity_weights = {
        "Weak": 1.0,
        "Partial": 0.5,
        "Strong": 0.0
    }

    total_severity = 0.0
    max_severity = len(skill_gap) * 1.0

    
    weak_skills = []
    partial_skills = []

    

    for item in skill_gap:
        status = item.get("status", "Weak")
        weight = severity_weights.get(status, 1.0)

        total_severity += weight

        if status == "Weak":
            weak_skills.append(item["skill"])
        elif status == "Partial":
            partial_skills.append(item["skill"])

    # Normalize and calculate readiness
    gap_ratio = total_severity / max_severity
    readiness_score = int((1 - gap_ratio) * 100)

    # Safety clamp
    readiness_score = max(0, min(100, readiness_score))

    # Insight summary
    if readiness_score >= 85:
        summary = "You are almost job-ready. Minor refinements needed."
    elif readiness_score >= 65:
        summary = "You are moderately ready. Focus on key gaps."
    elif readiness_score >= 40:
        summary = "You need structured learning to become job-ready."
    else:
        summary = "You are at an early stage for this role."

    return {
        "score": readiness_score,
        "summary": summary,
        "details": {
            "weak_skills": weak_skills,
            "partial_skills": partial_skills
        }
    }
