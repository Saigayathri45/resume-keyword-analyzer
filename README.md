# Resume Keyword Analyzer

A command-line tool that compares your resume against a job
description and tells you exactly which keywords you are missing,
so you can stop getting filtered out by ATS software before a
human even reads your resume.

---

## The Problem

Most companies run resumes through ATS (Applicant Tracking
Systems) before anyone actually reads them. If your resume does
not have the right keywords from the job posting, it gets rejected
automatically. I built this tool to take the guesswork out of
that process entirely.

---

## What It Does

- Pulls keywords from your resume and a job description
- Shows you what is matching and what is missing
- Gives you a match score so you know exactly where you stand
- Tells you which words to add to genuinely improve your chances

---

## Project Files

| File | Description |
|---|---|
| `project.py` | All the core logic |
| `test_project.py` | Tests using pytest |
| `requirements.txt` | Just one dependency: tabulate |
| `README.md` | You are reading it |

---

## How to Run

Install the dependency:

```
pip install -r requirements.txt
```

Then run it:

```
python project.py
```

You will be asked to either paste your resume and job description
directly into the terminal or point to a `.txt` file. Both
approaches work exactly the same way.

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

Suggestion: Incorporate missing keywords into your skills or
experience sections.
```

---

## Running the Tests

```
pytest test_project.py
```

---

## A Few Design Decisions Worth Explaining

**Sets over frequency counts** - ATS systems care whether a
keyword appears at all, not how many times it shows up. Using
sets keeps the logic clean and also prevents keyword stuffing
from inflating the score artificially.

**Minimal stopword list** - Words like "the", "and", and "with"
are noise that adds nothing to the analysis. I kept the stopword
list small and hardcoded to avoid pulling in heavy NLP libraries
for something this straightforward.

**tabulate for output** - This is purely a readability choice for
the terminal. It is a tiny dependency and makes the results
significantly easier to scan at a glance compared to raw text.

---

## Requirements

- Python 3.10 or higher
- tabulate: install with `pip install tabulate`
