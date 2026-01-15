
# import pandas as pd

# ROLE_SKILL_MAP_PATH = "datasets/role_skill_map.csv"


# def load_role_skill_map():
#     """
#     Load role → required skills mapping from CSV
#     Handles missing or invalid skill values safely
#     """
#     df = pd.read_csv(ROLE_SKILL_MAP_PATH)

#     role_skill_map = {}

#     for _, row in df.iterrows():
#         role = str(row["role"]).strip()

#         skills_raw = row["skills"]

#         # ✅ FIX: Handle NaN / float values safely
#         if pd.isna(skills_raw):
#             continue

#         skills = [
#             s.strip()
#             for s in str(skills_raw).split(",")
#             if s.strip()
#         ]

#         role_skill_map[role] = skills

#     return role_skill_map




# def calculate_role_match(skills_present):
#     """
#     Calculate match percentage for each role
#     """

#     role_skill_map = load_role_skill_map()
#     role_matches = []

#     for role, required_skills in role_skill_map.items():
#         common_skills = set(skills_present).intersection(required_skills)

#         if not required_skills:
#             match_percentage = 0
#         else:
#             match_percentage = int(
#                 (len(common_skills) / len(required_skills)) * 100
#             )



# def calculate_role_match(skills_present):
#     role_skill_map = load_role_skill_map()
#     role_matches =[]

#     # 🔍 DEBUG: Resume skills
#     print("\nDEBUG: Resume Skills:", skills_present)

#     for role, required_skills in role_skill_map.items():
#         common_skills = set(skills_present).intersection(required_skills)

#         # 🔍 DEBUG: Role-wise comparison
#         print(f"\nRole: {role}")
#         print("Required Skills:", required_skills)
#         print("Common Skills:", common_skills)

#         if not required_skills:
#             match_percentage = 0
#         else:
#             match_percentage = int(
#                 (len(common_skills) / len(required_skills)) * 100
#             )

#         # 🔍 DEBUG: Match percentage
#         print("Match Percentage:", match_percentage)

#         if match_percentage > 0:
#             role_matches.append({
#                 "name": role,
#                 "score": match_percentage,
#                 "common_skills": list(common_skills),
#                 "required_skills": required_skills
#             })
#         else:
#             print(f"DEBUG: Role '{role}' filtered out (0% match)")

#     role_matches.sort(key=lambda x: x["score"], reverse=True)
#     return role_matches



#         # ✅ Only include roles with > 0% match
#     if match_percentage > 0:
#         role_matches.append({
#         "name": role,
#         "score": match_percentage,
#         "common_skills": list(common_skills),
#         "required_skills": required_skills
#     })


#     role_matches.sort(key=lambda x: x["score"], reverse=True)

#     return role_matches

#--new code--

# import pandas as pd

# ROLE_SKILL_MAP_PATH = "datasets/role_skill_map.csv"


# def load_role_skill_map():
#     """
#     Load role → required skills mapping from CSV
#     Handles missing or invalid skill values safely
#     """
#     df = pd.read_csv(ROLE_SKILL_MAP_PATH)

#     role_skill_map = {}

#     for _, row in df.iterrows():
#         role = str(row["role"]).strip()
#         skills_raw = row["skills"]

#         # Handle NaN / float values safely
#         if pd.isna(skills_raw):
#             continue

#         skills = [
#             s.strip()
#             for s in str(skills_raw).split(",")
#             if s.strip()
#         ]

#         role_skill_map[role] = skills

#     return role_skill_map


# def calculate_role_match(skills_present):
#     role_skill_map = load_role_skill_map()
#     role_matches = []   # ✅ initialize list properly

#     # 🔍 DEBUG: Resume skills
#     print("\nDEBUG: Resume Skills:", skills_present)

#     # Normalize resume skills (case-insensitive)
#     resume_skills = set([s.lower().strip() for s in skills_present])

#     for role, required_skills in role_skill_map.items():

#         required_skills_norm = set(
#             [s.lower().strip() for s in required_skills]
#         )

#         common_skills = resume_skills.intersection(required_skills_norm)

#         # 🔍 DEBUG: Role-wise comparison
#         print(f"\nRole: {role}")
#         print("Required Skills:", required_skills)
#         print("Common Skills:", common_skills)

#         if not required_skills_norm:
#             match_percentage = 0
#         else:
#             raw_score = (len(common_skills) / len(required_skills_norm)) * 100
#             match_percentage = min(int(raw_score), 90)

#         # 🔍 DEBUG: Match percentage
#         print("Match Percentage:", match_percentage)

#         # ✅ Only include roles with > 0% match
#         if match_percentage > 0:
#             role_matches.append({
#                 "name": role,
#                 "score": match_percentage,
#                 "common_skills": list(common_skills),
#                 "required_skills": required_skills
#             })
#         else:
#             print(f"DEBUG: Role '{role}' filtered out (0% match)")

#     # Sort by match percentage (descending)
#     role_matches.sort(key=lambda x: x["score"], reverse=True)

#     # ✅ Optional: limit to top 5 roles
#     role_matches = role_matches[:5]

#     return role_matches




# new code
import pandas as pd
from modules.semantic_matcher import semantic_similarity

from modules.semantic_job_matcher import semantic_job_match


ROLE_SKILL_MAP_PATH = "datasets/role_skill_map.csv"


def load_role_skill_map():
    """
    Load role → required skills mapping from CSV.
    Handles missing or invalid values safely.
    """
    df = pd.read_csv(ROLE_SKILL_MAP_PATH)

    role_skill_map = {}

    for _, row in df.iterrows():
        role = str(row["role"]).strip()
        skills_raw = row["skills"]

        if pd.isna(skills_raw):
            continue

        skills = [
            s.strip().lower()
            for s in str(skills_raw).split(",")
            if s.strip()
        ]

        role_skill_map[role] = skills

    return role_skill_map


# def calculate_role_match(skills_present):

def calculate_role_match(skills_present, resume_text=None):

    """
    Hybrid role matching:
    70% semantic (BERT) + 30% exact overlap
    """

    semantic_scores = {}

    if resume_text:
        semantic_scores = semantic_job_match(resume_text)

    role_skill_map = load_role_skill_map()
    role_matches = []

    resume_skills = [s.lower() for s in skills_present]
    resume_skill_set = set(resume_skills)

    # 🔍 DEBUG
    print("\nDEBUG: Resume Skills:", resume_skills)

    for role, required_skills in role_skill_map.items():
        required_skill_set = set(required_skills)

        # --- Semantic similarity ---
        semantic_score = semantic_similarity(
            resume_skills,
            required_skills
        )

        # --- Exact overlap ---
        exact_overlap = (
            len(resume_skill_set.intersection(required_skill_set))
            / len(required_skill_set)
            if required_skill_set else 0
        )

        # --- Hybrid scoring ---
        # final_score = (0.7 * semantic_score) + (0.3 * exact_overlap)
        # match_percentage = int(final_score * 100)

#         rule_score = match_percentage / 100
#         semantic_score = semantic_scores.get(role, 0)

#         final_score = int((0.6 * rule_score + 0.4 * semantic_score) * 100
# )

    # --- Rule-based score ---
        rule_score = exact_overlap  # already between 0–1

    # --- Semantic score ---
        semantic_score = semantic_scores.get(role, 0)

    # --- Hybrid final score ---
        match_percentage = int((0.6 * rule_score + 0.4 * semantic_score) * 100)


        # Cap confidence
        match_percentage = min(match_percentage, 90)

        # 🔍 DEBUG
        print(
            f"{role} → semantic={semantic_score:.2f}, "
            f"exact={exact_overlap:.2f}, "
            f"final={match_percentage}%"
        )

        # Threshold to avoid noise
        if match_percentage >= 30:
            role_matches.append({
                "name": role,
                "score": match_percentage,
                "common_skills": list(resume_skill_set.intersection(required_skill_set)),
                "required_skills": required_skills
            })

    # Sort & keep top 5
    role_matches.sort(key=lambda x: x["score"], reverse=True)
    return role_matches[:5]
