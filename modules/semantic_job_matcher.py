import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

from models.skill_bert_loader import load_skill_bert

ROLE_DESC_PATH = "datasets/role_descriptions.csv"

# Load model once (important for performance)
model = load_skill_bert()


def load_role_descriptions():
    df = pd.read_csv(ROLE_DESC_PATH)
    return {
        row["role"]: row["description"]
        for _, row in df.iterrows()
    }


def semantic_role_similarity(resume_text, role_description):
    """
    Returns semantic similarity score between resume and role (0–1)
    """
    embeddings = model.encode(
        [resume_text, role_description],
        normalize_embeddings=True
    )

    similarity = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0]

    return float(similarity)


def semantic_job_match(resume_text):
    """
    Compute semantic similarity for all roles
    """
    role_descs = load_role_descriptions()
    scores = {}

    for role, desc in role_descs.items():
        scores[role] = semantic_role_similarity(resume_text, desc)

    return scores
