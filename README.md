# 🤖 AI Resume Screener

A lightweight, NLP-powered resume screening system built with pure Python. It parses plain-text resumes, extracts key information (skills, experience, education, contact details), scores candidates against job requirements, and ranks them — all with zero external dependencies.

---

## ✨ Features

- **Skill Extraction** — Matches 60+ technical skills across 6 categories (programming, web, databases, cloud, data science, tools)
- **Contact Parsing** — Extracts candidate name, email, and phone number using regex
- **Experience Detection** — Identifies years of experience from natural language patterns
- **Education Recognition** — Detects degree types (Bachelor's, Master's, PhD, etc.)
- **Match Scoring** — Scores each resume 0–100 based on required skills (70%) and experience (30%)
- **Batch Processing** — Screens an entire folder of resumes in one run
- **JSON Export** — Saves ranked results to a structured JSON file

---

## 📋 Requirements

- **Python 3.7+**
- No third-party packages required — uses only the Python standard library

---

## 🗂️ Project Structure

```
resume-screener/
├── resume_screener.py      # Main application
├── requirements.txt        # Dependency list (stdlib only)
├── README.md               # This file
└── resumes/                # Folder containing resume .txt files (you create this)
    ├── candidate_1.txt
    ├── candidate_2.txt
    └── ...
```

---

## 🚀 Getting Started

### 1. Clone or Download

```bash
git clone https://github.com/your-username/ai-resume-screener.git
cd ai-resume-screener
```

### 2. Prepare Resumes

Create a folder (e.g., `resumes/`) and place plain-text (`.txt`) resume files inside it. Each file should contain the full text of one candidate's resume.

### 3. Run the Screener

```bash
python resume_screener.py
```

You will be prompted to enter:
- **Required skills** (comma-separated, e.g., `python, django, postgresql`)
- **Minimum years of experience** (e.g., `3`)
- **Path to the resumes folder** (e.g., `resumes/`)

---

## 📌 Example Session

```
================================================================================
                         AI RESUME SCREENER
================================================================================

Enter Job Requirements:
----------------------------------------
Required skills (comma-separated): python, django, postgresql, docker
Minimum years of experience (0 if not required): 3

Enter folder path containing resumes (.txt files): resumes/

Processing 5 resumes...
--------------------------------------------------------------------------------

================================================================================
                         RESUME SCREENING RESULTS
================================================================================

1. Jane Smith (jane_smith.txt)
   Match Score: 92% | Status: Highly Qualified
   Email: jane@example.com
   Phone: +1-555-123-4567
   Experience: 5 years
   Education: b.tech
   Skills Found: 14
   Matched Skills: python, django, postgresql, docker
...

SUMMARY:
Total Resumes Screened: 5
Highly Qualified: 2
Qualified: 2
Not Qualified: 1
================================================================================

Save results to JSON file? (y/n): y
Results saved to screening_results.json
```

---

## 🏗️ How It Works

### Scoring Formula

| Criteria   | Weight | Details                                               |
|------------|--------|-------------------------------------------------------|
| Skills     | 70%    | Proportion of required skills found in the resume    |
| Experience | 30%    | Full points if experience meets minimum; partial otherwise |

### Status Thresholds

| Score     | Status            |
|-----------|-------------------|
| ≥ 70%     | Highly Qualified  |
| 50–69%    | Qualified         |
| < 50%     | Not Qualified     |

### Skill Categories

| Category     | Examples                                      |
|--------------|-----------------------------------------------|
| Programming  | Python, Java, JavaScript, Go, Rust, TypeScript |
| Web          | React, Angular, Django, Flask, Next.js        |
| Database     | MySQL, PostgreSQL, MongoDB, Redis, DynamoDB   |
| Cloud        | AWS, Azure, GCP, Docker, Kubernetes           |
| Data Science | TensorFlow, PyTorch, Pandas, NLP, scikit-learn|
| Tools        | Git, Jira, Agile, Tableau, Power BI           |

---

## 🔧 Programmatic Usage

You can also use the screener as a module in your own scripts:

```python
from resume_screener import ResumeScreener

screener = ResumeScreener()

job_requirements = {
    "skills": ["python", "docker", "postgresql"],
    "experience": 2
}

# Screen a single resume
result = screener.screen_resume("resumes/candidate.txt", job_requirements)
print(result)

# Screen all resumes in a folder
results = screener.screen_multiple_resumes("resumes/", job_requirements)
screener.print_results(results)
screener.save_results_to_json(results, "output.json")
```

---

## 📤 Output JSON Format

```json
[
  {
    "filename": "jane_smith.txt",
    "name": "Jane Smith",
    "email": "jane@example.com",
    "phone": "+1-555-123-4567",
    "skills": ["docker", "django", "postgresql", "python", "git"],
    "experience": 5,
    "education": ["b.tech"],
    "matched_skills": ["python", "django", "postgresql", "docker"],
    "match_score": 92,
    "status": "Highly Qualified"
  }
]
```

---

## ⚠️ Limitations

- Only supports `.txt` resume files (PDF/DOCX not supported out of the box)
- Name extraction uses a simple heuristic (first capitalized line ≤ 4 words)
- Experience extraction picks the highest number found — may be inaccurate for complex formats
- Skills matching is keyword-based; does not understand context or synonyms

---

## 🛠️ Possible Enhancements

- Add PDF/DOCX parsing with `pdfplumber` or `python-docx`
- Integrate spaCy or NLTK for more accurate NLP extraction
- Add a web UI using Flask or Streamlit
- Support weighted skill categories or custom scoring rules
- Add LinkedIn profile URL extraction

---

## 📄 License

This project is licensed under the MIT License. See `LICENSE` for details.
