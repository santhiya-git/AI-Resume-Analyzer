import re


def calculate_ats_score(
    resume_skills,
    jd_skills,
    email,
    phone,
    resume_text
):

    breakdown = {}

    strengths = []

    weaknesses = []

    recommendations = []

    score = 0

    resume_lower = resume_text.lower()

    # -------------------------------
    # Skill Match (50)
    # -------------------------------

    matched = len(set(resume_skills).intersection(set(jd_skills)))

    total = len(jd_skills)

    if total == 0:
        skill_score = 0
    else:
        skill_score = round((matched / total) * 50)

    breakdown["Skill Match"] = skill_score

    score += skill_score

    if skill_score >= 40:
        strengths.append("Excellent skill match with the Job Description.")
    elif skill_score >= 25:
        strengths.append("Good technical skill match.")
    else:
        weaknesses.append("Low skill match with Job Description.")
        recommendations.append("Learn the missing technical skills.")

    # -------------------------------
    # Contact Information (10)
    # -------------------------------

    contact = 0

    if email != "Not Found":
        contact += 5
    else:
        weaknesses.append("Email not detected.")

    if phone != "Not Found":
        contact += 5
    else:
        weaknesses.append("Phone number missing.")

    breakdown["Contact Information"] = contact

    score += contact

    # -------------------------------
    # Resume Sections (20)
    # -------------------------------

    section_score = 0

    required_sections = [

        "education",

        "experience",

        "project",

        "skills"

    ]

    found = 0

    for section in required_sections:

        if section in resume_lower:

            found += 1

    section_score = found * 5

    breakdown["Resume Sections"] = section_score

    score += section_score

    if found < 4:
        recommendations.append(
            "Include all major resume sections."
        )

    # -------------------------------
    # Formatting (10)
    # -------------------------------

    formatting = 0

    words = len(resume_text.split())

    if words <= 700:
        formatting += 5
    else:
        recommendations.append(
            "Reduce resume length to one page."
        )

    bullets = resume_text.count("•") + resume_text.count("-")

    if bullets >= 5:
        formatting += 5
    else:
        recommendations.append(
            "Use bullet points to improve readability."
        )

    breakdown["Formatting"] = formatting

    score += formatting

    # -------------------------------
    # GitHub & LinkedIn (5)
    # -------------------------------

    profile_score = 0

    if "github.com" in resume_lower:

        profile_score += 2

        strengths.append("GitHub profile detected.")

    else:

        recommendations.append("Add your GitHub profile.")

    if "linkedin.com" in resume_lower:

        profile_score += 3

        strengths.append("LinkedIn profile detected.")

    else:

        recommendations.append("Add your LinkedIn profile.")

    breakdown["Professional Profiles"] = profile_score

    score += profile_score

    # -------------------------------
    # Quantified Achievements (5)
    # -------------------------------

    achievement_score = 0

    numbers = re.findall(r"\d+%", resume_text)

    if len(numbers) > 0:

        achievement_score = 5

        strengths.append("Quantified achievements found.")

    else:

        recommendations.append(
            "Add measurable achievements (e.g., Improved accuracy by 20%)."
        )

    breakdown["Achievements"] = achievement_score

    score += achievement_score

    # -------------------------------

    if score > 100:
        score = 100

    return (
        round(score),
        breakdown,
        strengths,
        weaknesses,
        recommendations
    )