import pandas as pd

DATASET_PATH = "datasets/final_resume_dataset_2500.csv"


def generate_roadmap(skill_gap, experience_years, education_level):
    """
    Phase 2 Roadmap Generator

    Inputs:
    - skill_gap: list[str]
    - experience_years: int
    - education_level: str

    Output:
    - list of roadmap dictionaries
    """

    roadmap = []

    for skill in skill_gap:
        modules, duration = _get_modules_for_skill(
            skill,
            experience_years,
            education_level
        )

        roadmap.append({
            "skill": skill,
            "learning_modules": modules,
            "estimated_weeks": duration
        })

    return roadmap


def _get_modules_for_skill(skill, experience_years, education_level):
    """
    Rule-based roadmap logic (Phase 2)
    This WILL be replaced by ML / BERT later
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
