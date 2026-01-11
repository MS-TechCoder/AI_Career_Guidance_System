from sentence_transformers import SentenceTransformer
import os

MODEL_NAME = "all-MiniLM-L6-v2"

# Model will be saved here after first download
MODEL_PATH = "model_saved/skill_bert"


def load_skill_bert():
    """
    Load Sentence-BERT model.
    Downloads once and reuses from disk.
    """
    if not os.path.exists(MODEL_PATH):
        os.makedirs(MODEL_PATH, exist_ok=True)
        model = SentenceTransformer(MODEL_NAME)
        model.save(MODEL_PATH)
    else:
        model = SentenceTransformer(MODEL_PATH)

    return model
