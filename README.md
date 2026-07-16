# 🚀 ResumeIQ AI – Intelligent ATS Resume Analyzer

ResumeIQ AI is an AI-powered ATS (Applicant Tracking System) Resume Analyzer that helps job seekers evaluate how well their resume matches a specific Job Description (JD).

The application extracts information from a PDF resume, compares it with a pasted job description, calculates an ATS score, identifies missing skills, and provides actionable recommendations to improve the resume.

---

## 📌 Features

✅ Upload Resume (PDF)

✅ Paste Job Description

✅ Extract Candidate Information
- Name
- Email
- Phone Number

✅ Resume Skill Extraction

✅ Job Description Skill Extraction

✅ ATS Score Calculation

✅ Score Breakdown

✅ Matched Skills

✅ Missing Skills

✅ Resume Strengths

✅ Resume Weaknesses

✅ AI-based Recommendations

✅ Clean & Responsive Dashboard

---

## 🛠 Tech Stack

### Backend
- Python
- Flask

### Frontend
- HTML5
- CSS3
- Bootstrap 5
- Jinja2

### Libraries
- pdfplumber
- spaCy
- Regular Expressions (Regex)

---

## 📂 Project Structure

```
ResumeIQ-AI
│
├── backend
│   ├── analyzer
│   │   ├── ats.py
│   │   └── skill_matcher.py
│   │
│   ├── resume_parser
│   │   └── parser.py
│   │
│   └── app.py
│
├── frontend
│   ├── static
│   │   └── css
│   │       └── style.css
│   │
│   └── templates
│       ├── index.html
│       └── result.html
│
├── uploads
│
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/ResumeIQ-AI.git
```

```bash
cd ResumeIQ-AI
```

---

### Create Virtual Environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Mac/Linux

```bash
source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install flask
pip install pdfplumber
pip install python-docx
pip install spacy
```

Download spaCy model

```bash
python -m spacy download en_core_web_sm
```

---

## ▶️ Run Application

Go to backend folder

```bash
cd backend
```

Run

```bash
python app.py
```

Open browser

```
http://127.0.0.1:5000
```

---

## 💻 How It Works

1. Upload Resume PDF

2. Paste Job Description

3. Click **Analyze Resume**

4. ResumeIQ AI

- Extracts Resume Text
- Extracts Candidate Details
- Extracts Skills
- Compares Resume with Job Description
- Calculates ATS Score
- Generates Recommendations

---

## 📊 ATS Score Parameters

| Category | Weight |
|-----------|--------|
| Skill Match | 50 |
| Resume Sections | 20 |
| Contact Information | 10 |
| Formatting | 10 |
| Professional Profiles | 5 |
| Achievements | 5 |

---

## 📸 Screenshots

### Home Page

(Add Screenshot Here)

---

### Dashboard

(Add Screenshot Here)

---

### ATS Score

(Add Screenshot Here)

---

## 🔮 Future Improvements

- AI Resume Rewriting
- Resume PDF Report Download
- Multiple Resume Templates
- Resume Grammar Checking
- Interview Question Generator
- Resume Ranking
- Resume History
- Cloud Deployment
- User Authentication

---

## 🎯 Use Cases

- Students
- Fresh Graduates
- Job Seekers
- Placement Preparation
- Resume Improvement

---

## 👩‍💻 Author

**Santhiya Murugesan**

Computer Science Engineering Student

GitHub:
(Add Your GitHub Link)

LinkedIn:
(Add Your LinkedIn Link)

Email:
santhiyagsk005@gmail.com

---

## ⭐ Support

If you found this project useful,

⭐ Star this repository.

🍴 Fork it.

💙 Feel free to contribute.

---

## 📄 License

This project is developed for learning and portfolio purposes.
