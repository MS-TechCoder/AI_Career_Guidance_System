from models.skill_bert_loader import load_skill_bert
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Load model ONCE (important)
model = load_skill_bert()


def semantic_similarity(resume_skills, role_skills):
    """
    Computes semantic similarity between resume skills and role skills.
    Returns a score between 0 and 1.
    """

    if not resume_skills or not role_skills:
        return 0.0

    resume_embeddings = model.encode(resume_skills)
    role_embeddings = model.encode(role_skills)

    similarity_matrix = cosine_similarity(resume_embeddings, role_embeddings)

    # For each role skill, take best matching resume skill
    max_similarities = similarity_matrix.max(axis=0)

    return float(np.mean(max_similarities))
