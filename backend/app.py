from flask import Flask, render_template, request
import os

from resume_parser.parser import (
    extract_text,
    extract_name,
    extract_email,
    extract_phone,
    extract_skills
)



from analyzer.skill_matcher import compare_skills
from analyzer.ats import calculate_ats_score


app = Flask(
    __name__,
    template_folder="../frontend/templates",
    static_folder="../frontend/static"
)

UPLOAD_FOLDER = "../uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    # -------------------------------
    # Check Files
    # -------------------------------

    if "resume" not in request.files:
        return "Resume file not found."
    resume = request.files["resume"]

    job_description = request.form["job_description"]
    

    # -------------------------------
    # Save Files
    # -------------------------------

    resume_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        resume.filename
    )

    resume.save(resume_path)



    # -------------------------------
    # Extract Text
    # -------------------------------

    resume_text = extract_text(resume_path)

    jd_text = job_description

    # -------------------------------
    # Resume Details
    # -------------------------------

    name = extract_name(resume_text)

    email = extract_email(resume_text)

    phone = extract_phone(resume_text)

    resume_skills = extract_skills(resume_text)

    jd_skills = extract_skills(jd_text)

    # -------------------------------
    # Compare Skills
    # -------------------------------

    matched_skills, missing_skills = compare_skills(
        resume_skills,
        jd_skills
    )

    # -------------------------------
    # ATS Score
    # -------------------------------

    (
    ats_score,
    breakdown,
    strengths,
    weaknesses,
    recommendations
    ) = calculate_ats_score(
    resume_skills,
    jd_skills,
    email,
    phone,
    resume_text
    )

    # -------------------------------
    # Strengths
    # -------------------------------

    strengths = []

    if len(matched_skills) >= 5:
        strengths.append("Strong skill match with Job Description.")

    if "Git" in resume_skills:
        strengths.append("Version control knowledge detected.")

    if "Java" in resume_skills:
        strengths.append("Java programming skills found.")

    if "SQL" in resume_skills:
        strengths.append("Database skills identified.")

    if email != "Not Found":
        strengths.append("Professional contact information available.")

    # -------------------------------
    # Recommendations
    # -------------------------------

    recommendations = []

    if "Docker" in missing_skills:
        recommendations.append("Learn Docker.")

    if "AWS" in missing_skills:
        recommendations.append("Learn AWS Cloud.")

    if "Spring Boot" in missing_skills:
        recommendations.append("Build a Spring Boot project.")

    if "REST API" in missing_skills:
        recommendations.append("Mention REST API experience.")

    if len(matched_skills) < 5:
        recommendations.append("Improve skill match for this role.")

    if len(recommendations) == 0:
        recommendations.append("Excellent Resume! Minor improvements only.")

    # -------------------------------
    # Render Dashboard
    # -------------------------------

    return render_template(

    "result.html",

    name=name,

    email=email,

    phone=phone,

    ats_score=ats_score,

    breakdown=breakdown,

    resume_skills=resume_skills,

    jd_skills=jd_skills,

    matched=matched_skills,

    missing=missing_skills,

    strengths=strengths,

    weaknesses=weaknesses,

    recommendations=recommendations

)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=True)