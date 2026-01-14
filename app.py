# from flask import Flask, render_template, request, session
# import os

# from modules.resume_parser import parse_resume
# from modules.skill_extractor import extract_skills
# from modules.role_matcher import calculate_role_match, load_role_skill_map
# from modules.skill_gap import find_skill_gap
# from modules.roadmap_engine import generate_roadmap

# from modules.readiness_score import calculate_readiness


# app = Flask(__name__)

# # 🔑 REQUIRED FOR SESSION
# app.secret_key = "ai-career-guidance-secret-key"

# UPLOAD_FOLDER = "datasets/uploads"
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)
# app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# # ================= HOME =================
# @app.route("/")
# def index():
#     return render_template("index.html")


# # ================= ANALYZE RESUME =================
# @app.route("/analyze", methods=["POST"])
# def analyze():
#     try:
#         resume_file = request.files["resume"]

#         resume_path = os.path.join(
#             app.config["UPLOAD_FOLDER"],
#             resume_file.filename
#         )
#         resume_file.save(resume_path)

#         resume_text = parse_resume(resume_path)
#         skills_present = extract_skills(resume_text)

#         # ✅ SAVE TO SESSION (CRITICAL)
#         session["skills_present"] = skills_present
#         role_matches = calculate_role_match(skills_present)

#         # ✅ SAVE FOR BACK NAVIGATION
#         session["role_matches"] = role_matches

#         return render_template(
#             "role_matches.html",
#             role_matches=role_matches
#         )

#     except Exception as e:
#         return render_template("error.html", error=str(e))


# # ================= SELECT ROLE =================
# @app.route("/select_role", methods=["POST"])
# def select_role():
#     role = request.form.get("role")
#     skills_present = session.get("skills_present")

#     if not role or not skills_present:
#         return render_template(
#             "error.html",
#             error="Session expired. Please upload your resume again."
#         )

#     return render_template(
#         "role_detail.html",
#         role=role,
#         skills_present=skills_present
#     )


# # ================= VIEW SKILL GAP =================
# @app.route("/view_skill_gap", methods=["POST"])
# def view_skill_gap():
#     role = request.form.get("role")
#     skills_present = session.get("skills_present")
#     role_skill_map = load_role_skill_map()

#     if not role or not skills_present or role not in role_skill_map:
#         return render_template(
#             "error.html",
#             error="Session expired or invalid role selection."
#         )

#     skills_required = role_skill_map[role]

#  # ✅ CACHING (CORRECTLY INDENTED)
#     cache_key = f"skill_gap_{role}"

#     if cache_key not in session:
#         session[cache_key] = find_skill_gap(
#             skills_present,
#             skills_required
#         )

#     skill_gap = session[cache_key]

#     return render_template(
#         "role_detail.html",
#         role=role,
#         skills_present=skills_present,
#         skill_gap=skill_gap
#     )


# # ================= GENERATE ROADMAP =================
# @app.route("/generate_roadmap", methods=["POST"])
# def generate_learning_roadmap():
#     role = request.form.get("role")
#     skills_present = session.get("skills_present")
#     role_skill_map = load_role_skill_map()

#     if not role or not skills_present or role not in role_skill_map:
#         return render_template(
#             "error.html",
#             error="Session expired or invalid role selection."
#         )

#     skills_required = role_skill_map[role]

    
#     gap_cache_key = f"skill_gap_{role}"
#     roadmap_cache_key = f"roadmap_{role}"

#     if gap_cache_key not in session:
#         session[gap_cache_key] = find_skill_gap(
#             skills_present,
#             skills_required
#         )

#     if roadmap_cache_key not in session:
#         session[roadmap_cache_key] = generate_roadmap(
#             session[gap_cache_key],
#             session.get("experience_years", 0),
#             session.get("education_level", "bachelors")
#         )

#     return render_template(
#         "role_detail.html",
#         role=role,
#         skills_present=skills_present,
#         skill_gap=session[gap_cache_key],
#         roadmap=session[roadmap_cache_key]
#     )

#     experience_years = session.get("experience_years", 0)
#     education_level = session.get("education_level", "bachelors")

#     roadmap = generate_roadmap(
#         skill_gap,
#         experience_years,
#         education_level
#     )

#     return render_template(
#         "role_detail.html",
#         role=role,
#         skills_present=skills_present,
#         skill_gap=skill_gap,
#         roadmap=roadmap
#     )
# # recommendation
# @app.route("/recommendations")
# def recommendations():
#     role_matches = session.get("role_matches")

#     if not role_matches:
#         return render_template(
#             "error.html",
#             error="Session expired. Please upload your resume again."
#         )

#     return render_template(
#         "role_matches.html",
#         role_matches=role_matches
#     )


# # ================= RUN APP (ALWAYS LAST) =================
# if __name__ == "__main__":
#     app.run(debug=True)




# new code(included readiness score)
from flask import Flask, render_template, request, session
import os

from modules.resume_parser import parse_resume
from modules.skill_extractor import extract_skills
from modules.role_matcher import calculate_role_match, load_role_skill_map
from modules.skill_gap import find_skill_gap
from modules.roadmap_engine import generate_roadmap
from modules.readiness_score import calculate_readiness


app = Flask(__name__)

# 🔑 REQUIRED FOR SESSION
app.secret_key = "ai-career-guidance-secret-key"

UPLOAD_FOLDER = "datasets/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# ================= HOME =================
@app.route("/")
def index():
    return render_template("index.html")


# ================= ANALYZE RESUME =================
@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        resume_file = request.files["resume"]

        resume_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            resume_file.filename
        )
        resume_file.save(resume_path)

        resume_text = parse_resume(resume_path)
        skills_present = extract_skills(resume_text)

        # ✅ SAVE TO SESSION
        session["skills_present"] = skills_present

        role_matches = calculate_role_match(skills_present)

        # ✅ SAVE FOR BACK NAVIGATION
        session["role_matches"] = role_matches

        return render_template(
            "role_matches.html",
            role_matches=role_matches
        )

    except Exception as e:
        return render_template("error.html", error=str(e))


# ================= SELECT ROLE =================
@app.route("/select_role", methods=["POST"])
def select_role():
    role = request.form.get("role")
    skills_present = session.get("skills_present")

    if not role or not skills_present:
        return render_template(
            "error.html",
            error="Session expired. Please upload your resume again."
        )

    return render_template(
        "role_detail.html",
        role=role,
        skills_present=skills_present
    )


# ================= VIEW SKILL GAP =================
@app.route("/view_skill_gap", methods=["POST"])
def view_skill_gap():
    role = request.form.get("role")
    skills_present = session.get("skills_present")
    role_skill_map = load_role_skill_map()

    if not role or not skills_present or role not in role_skill_map:
        return render_template(
            "error.html",
            error="Session expired or invalid role selection."
        )

    skills_required = role_skill_map[role]

    # ---------- Skill Gap Cache ----------
    gap_cache_key = f"skill_gap_{role}"

    if gap_cache_key not in session:
        session[gap_cache_key] = find_skill_gap(
            skills_present,
            skills_required
        )

    skill_gap = session[gap_cache_key]

    # ---------- Readiness Cache (NEW) ----------
    readiness_key = f"readiness_{role}"

    if readiness_key not in session:
        session[readiness_key] = calculate_readiness(skill_gap)

    readiness = session[readiness_key]

    return render_template(
        "role_detail.html",
        role=role,
        skills_present=skills_present,
        skill_gap=skill_gap,
        readiness=readiness
    )


# ================= GENERATE ROADMAP =================
@app.route("/generate_roadmap", methods=["POST"])
def generate_learning_roadmap():
    role = request.form.get("role")
    skills_present = session.get("skills_present")
    role_skill_map = load_role_skill_map()

    if not role or not skills_present or role not in role_skill_map:
        return render_template(
            "error.html",
            error="Session expired or invalid role selection."
        )

    skills_required = role_skill_map[role]

    gap_cache_key = f"skill_gap_{role}"
    roadmap_cache_key = f"roadmap_{role}"
    readiness_key = f"readiness_{role}"

    # ---------- Skill Gap ----------
    if gap_cache_key not in session:
        session[gap_cache_key] = find_skill_gap(
            skills_present,
            skills_required
        )

    skill_gap = session[gap_cache_key]

    # ---------- Roadmap ----------
    if roadmap_cache_key not in session:
        session[roadmap_cache_key] = generate_roadmap(
            skill_gap,
            session.get("experience_years", 0),
            session.get("education_level", "bachelors")
        )

    roadmap = session[roadmap_cache_key]

    # ---------- Readiness ----------
    if readiness_key not in session:
        session[readiness_key] = calculate_readiness(skill_gap)

    readiness = session[readiness_key]

    return render_template(
        "role_detail.html",
        role=role,
        skills_present=skills_present,
        skill_gap=skill_gap,
        roadmap=roadmap,
        readiness=readiness
    )


# ================= BACK TO RECOMMENDATIONS =================
@app.route("/recommendations")
def recommendations():
    role_matches = session.get("role_matches")

    if not role_matches:
        return render_template(
            "error.html",
            error="Session expired. Please upload your resume again."
        )

    return render_template(
        "role_matches.html",
        role_matches=role_matches
    )


# ================= RUN APP =================
if __name__ == "__main__":
    app.run(debug=True)
