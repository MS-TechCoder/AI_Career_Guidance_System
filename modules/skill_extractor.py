import re

# Simple skill vocabulary (will be replaced by Skill-BERT later)
SKILL_DB = [
    "python", "java", "sql", "machine learning", "deep learning",
    "nlp", "flask", "django", "docker", "aws", "pandas",
    "numpy", "tensorflow", "pytorch", "git", "linux"
]


def extract_skills(text):
    """
    Extract skills from resume text using keyword matching
    """
    text = text.lower()
    found_skills = set()

    for skill in SKILL_DB:
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, text):
            found_skills.add(skill.title())

    return sorted(found_skills)
