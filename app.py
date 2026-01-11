# from flask import Flask, render_template, request
# import os

# from modules.resume_parser import parse_resume
# from modules.skill_extractor import extract_skills
# from modules.role_matcher import get_required_skills
# from modules.skill_gap import find_skill_gap

# app = Flask(__name__)

# UPLOAD_FOLDER = "datasets/sample_resumes"
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)
# app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# @app.route("/")
# def index():
#     return render_template("index.html")


# @app.route("/analyze", methods=["POST"])
# def analyze():
#     try:
#         # 1. Get form inputs
#         resume_file = request.files["resume"]
#         target_role = request.form["role"]

#         resume_path = os.path.join(app.config["UPLOAD_FOLDER"], resume_file.filename)
#         resume_file.save(resume_path)

#         # 2. Resume parsing
#         resume_text = parse_resume(resume_path)

#         # 3. Skill extraction
#         skills_present = extract_skills(resume_text)

#         # 4. Role skill mapping
#         skills_required = get_required_skills(target_role)

#         # 5. Skill gap detection
#         skill_gap = find_skill_gap(skills_present, skills_required)

#         return render_template(
#             "result.html",
#             role=target_role,
#             skills_present=skills_present,
#             skills_required=skills_required,
#             skill_gap=skill_gap
#         )

#     except Exception as e:
#         return render_template("error.html", error=str(e))


# @app.route("/about")
# def about():
#     return render_template("about.html")


# @app.route("/contact")
# def contact():
#     return render_template("contact.html")


# if __name__ == "__main__":
#     app.run(debug=True)

# ---new code--

# from flask import Flask, render_template, request
# import os

# from modules.resume_parser import parse_resume
# from modules.skill_extractor import extract_skills
# from modules.role_matcher import get_required_skills
# from modules.skill_gap import find_skill_gap
# from modules.roadmap_engine import generate_roadmap

# app = Flask(__name__)

# UPLOAD_FOLDER = "datasets/uploads"
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)
# app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# @app.route("/")
# def index():
#     return render_template("index.html")


# @app.route("/analyze", methods=["POST"])
# def analyze():
#     try:
#         resume_file = request.files["resume"]
#         target_role = request.form["role"]
#         experience_years = int(request.form["experience_years"])
#         education_level = request.form["education_level"]

#         resume_path = os.path.join(app.config["UPLOAD_FOLDER"], resume_file.filename)
#         resume_file.save(resume_path)

#         resume_text = parse_resume(resume_path)
#         skills_present = extract_skills(resume_text)
#         skills_required = get_required_skills(target_role)
#         skill_gap = find_skill_gap(skills_present, skills_required)

#         roadmap = generate_roadmap(
#             skill_gap,
#             experience_years,
#             education_level
#         )

#         return render_template(
#             "result.html",
#             role=target_role,
#             skills_present=skills_present,
#             skill_gap=skill_gap,
#             roadmap=roadmap
#         )

#     except Exception as e:
#         return render_template("error.html", error=str(e))


# if __name__ == "__main__":
#     app.run(debug=True)

#--new code--
from flask import Flask, render_template, request
import os

from modules.resume_parser import parse_resume
from modules.skill_extractor import extract_skills
from modules.role_matcher import calculate_role_match

app = Flask(__name__)

UPLOAD_FOLDER = "datasets/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def index():
    return render_template("index.html")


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

        role_matches = calculate_role_match(skills_present)

        return render_template(
            "role_matches.html",
            skills_present=skills_present,
            role_matches=role_matches
        )

    except Exception as e:
        return render_template("error.html", error=str(e))


if __name__ == "__main__":
    app.run(debug=True)

