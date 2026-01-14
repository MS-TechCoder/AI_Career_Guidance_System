# import pandas as pd

# DATASET_PATH = "datasets/final_resume_dataset_2500.csv"


# def generate_roadmap(skill_gap, experience_years, education_level):
#     """
#     Phase 2 Roadmap Generator

#     Inputs:
#     - skill_gap: list[str]
#     - experience_years: int
#     - education_level: str

#     Output:
#     - list of roadmap dictionaries
#     """

#     roadmap = []

#     for skill in skill_gap:
#         modules, duration = _get_modules_for_skill(
#             skill,
#             experience_years,
#             education_level
#         )

#         roadmap.append({
#             "skill": skill,
#             "learning_modules": modules,
#             "estimated_weeks": duration
#         })

#     return roadmap


# def _get_modules_for_skill(skill, experience_years, education_level):
#     """
#     Rule-based roadmap logic (Phase 2)
#     This WILL be replaced by ML / BERT later
#     """

#     SKILL_ROADMAPS = {
#         "Python": [
#             "Python Basics",
#             "Data Structures",
#             "OOP in Python",
#             "Libraries (NumPy, Pandas)"
#         ],
#         "Machine Learning": [
#             "Supervised Learning",
#             "Unsupervised Learning",
#             "Model Evaluation",
#             "Feature Engineering"
#         ],
#         "Deep Learning": [
#             "Neural Networks",
#             "Backpropagation",
#             "CNN",
#             "RNN",
#             "Transformers"
#         ],
#         "SQL": [
#             "Basic Queries",
#             "Joins",
#             "Indexes",
#             "Query Optimization"
#         ],
#         "Docker": [
#             "Containers Basics",
#             "Docker CLI",
#             "Docker Compose"
#         ]
#     }

#     modules = SKILL_ROADMAPS.get(
#         skill,
#         ["Fundamentals", "Intermediate Concepts", "Advanced Usage"]
#     )

#     # -------- Experience-based personalization --------
#     if experience_years >= 3:
#         modules = modules[1:]
#         duration = 2
#     else:
#         duration = 4

#     # -------- Education-based personalization --------
#     if education_level.lower() in ["masters", "phd"]:
#         duration -= 1

#     return modules, max(duration, 1)

# new code
import pandas as pd

DATASET_PATH = "datasets/final_resume_dataset_2500.csv"


def generate_roadmap(skill_gap, experience_years, education_level):
    """
    Phase 3.5 Roadmap Generator (Backward Compatible)

    Inputs:
    - skill_gap:
        Phase 2 → list[str]
        Phase 3.5 → list[dict] with keys: skill, status, similarity
    - experience_years: int
    - education_level: str

    Output:
    - list of roadmap dictionaries
    """

    roadmap = []

    # 🔁 Handle both old & new formats safely
    normalized_skill_gap = []

    for item in skill_gap:
        if isinstance(item, dict):
            normalized_skill_gap.append(item)
        else:
            normalized_skill_gap.append({
                "skill": item,
                "status": "Weak"
            })

    # Priority order for Phase 3.5
    priority_order = {"Weak": 1, "Partial": 2, "Strong": 3}
    normalized_skill_gap.sort(
        key=lambda x: priority_order.get(x["status"], 3)
    )

    for gap in normalized_skill_gap:
        skill = gap["skill"]
        status = gap["status"]

        modules, duration = _get_modules_for_skill(
            skill,
            experience_years,
            education_level
        )

        # 🔹 Adjust duration based on semantic gap severity
        if status == "Weak":
            duration += 1
        elif status == "Partial":
            duration = max(duration - 1, 1)

        roadmap.append({
            "skill": skill,
            "gap_status": status,
            "learning_modules": modules,
            "estimated_weeks": duration
        })

    return roadmap


def _get_modules_for_skill(skill, experience_years, education_level):
    """
    Rule-based roadmap logic (Phase 2)
    Safely extended for Phase 3.5
    """

    SKILL_ROADMAPS = {
        "Python": [
            "Python Basics",
            "Data Structures",
            "OOP in Python",
            "Libraries (NumPy, Pandas)"
        ],
        "Machine Learning": [
            "Supervised Learning",
            "Unsupervised Learning",
            "Model Evaluation",
            "Feature Engineering"
        ],
        "Deep Learning": [
            "Neural Networks",
            "Backpropagation",
            "CNN",
            "RNN",
            "Transformers"
        ],
        "SQL": [
            "Basic Queries",
            "Joins",
            "Indexes",
            "Query Optimization"
        ],
        "Docker": [
            "Containers Basics",
            "Docker CLI",
            "Docker Compose"
        ]
    }

    modules = SKILL_ROADMAPS.get(
        skill,
        ["Fundamentals", "Intermediate Concepts", "Advanced Usage"]
    )

    # -------- Experience-based personalization --------
    if experience_years >= 3:
        modules = modules[1:]
        duration = 2
    else:
        duration = 4

    # -------- Education-based personalization --------
    if education_level.lower() in ["masters", "phd"]:
        duration -= 1

    return modules, max(duration, 1)
