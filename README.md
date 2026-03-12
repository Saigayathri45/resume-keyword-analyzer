# Resume Keyword Analyzer

A command-line tool that compares your resume against a job description and tells you exactly which keywords you're missing — so you can stop getting filtered out by ATS software before a human even reads your resume.

---

## The Problem

Most companies run resumes through ATS (Applicant Tracking Systems) before anyone actually reads them. If your resume doesn't have the right keywords from the job posting, it gets rejected automatically. I built this tool to take the guesswork out of that process.

---

## What It Does

- Pulls keywords from your resume and a job description
- Shows you what's matching and what's missing
- Gives you a match score so you know where you stand
- Tells you exactly which words to add to improve your chances

---

## Project Files

| File | Description |
|------|-------------|
| `project.py` | All the core logic |
| `test_project.py` | Tests using pytest |
| `requirements.txt` | Just one dependency — `tabulate` |
| `README.md` | You're reading it |

---

## How to Run

Install the dependency:
```bash
pip install -r requirements.txt
```

Run it:
```bash
python project.py
```

You'll be asked to either paste your resume/job description directly or point to a `.txt` file. It works either way.

---

## Example Output

```
Match Score: 60.0%
+--------------------------------+-----------------------------+
| Category                       | Keywords                    |
+================================+=============================+
| Matched Keywords               | pandas, python, sql         |
+--------------------------------+-----------------------------+
| Missing Keywords (Add these!)  | aws, docker                 |
+--------------------------------+-----------------------------+

Suggestion: Incorporate missing keywords into your skills or experience sections.
```

---

## Running the Tests

```bash
pytest test_project.py
```

---

## A Few Design Decisions

**Sets over frequency counts** — ATS systems care whether a keyword appears, not how many times. Using sets keeps the logic clean and prevents keyword-stuffing from inflating the score.

**Minimal stopword list** — Words like "the", "and", "with" are noise. I kept the stopword list small and hardcoded to avoid pulling in heavy NLP libraries for something this straightforward.

**tabulate for output** — Purely for readability in the terminal. It's a tiny dependency and makes the results a lot easier to scan quickly.

---

## Requirements

- Python 3.10+
- `tabulate` — install with `pip install tabulate`
