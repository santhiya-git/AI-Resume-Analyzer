import pdfplumber
import re
import json
import os


def extract_text(pdf_path):

    text = ""

    with pdfplumber.open(pdf_path) as pdf:

        for page in pdf.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


def extract_email(text):

    email = re.findall(r'[\w\.-]+@[\w\.-]+', text)

    return email[0] if email else "Not Found"


def extract_phone(text):

    phone = re.findall(r'\+?\d[\d\s-]{8,15}', text)

    return phone[0] if phone else "Not Found"


def extract_name(text):

    lines = text.split("\n")

    for line in lines:

        line = line.strip()

        if len(line) > 3 and len(line.split()) <= 4:

            if "@" not in line and not any(char.isdigit() for char in line):

                return line

    return "Not Found"


def extract_skills(text):

    dataset_path = os.path.join(
        os.path.dirname(__file__),
        "..",
        "..",
        "datasets",
        "skills.json"
    )

    with open(dataset_path, "r") as f:

        skills = json.load(f)

    found = []

    lower = text.lower()

    for skill in skills:

        if skill.lower() in lower:

            found.append(skill)

    return sorted(list(set(found)))