import re
import string
from collections import Counter
from tabulate import tabulate  # For pretty tables; remove if no deps wanted

def main():
    print("Welcome to Resume Keyword Analyzer!")
    print("This tool helps optimize your resume for ATS by matching keywords against a job description.\n")

    # Get inputs
    resume_text = get_input_text("resume")
    job_desc_text = get_input_text("job description")

    # Extract keywords
    resume_keywords = extract_keywords(resume_text)
    job_keywords = extract_keywords(job_desc_text)

    # Analyze
    common, missing, score = analyze_match(resume_keywords, job_keywords)

    # Display
    display_results(common, missing, score)

def get_input_text(input_type):
    """
    Get text input from user: either pasted or from a file.
    """
    while True:
        choice = input(f"Enter {input_type} as (1) pasted text or (2) file path: ").strip()
        if choice == "1":
            print(f"Paste your {input_type} text below (end with blank line):")
            lines = []
            while True:
                line = input()
                if not line:
                    break
                lines.append(line)
            text = " ".join(lines)
            if text:
                return text
            else:
                print("Error: Empty input. Try again.")
        elif choice == "2":
            path = input(f"Enter {input_type} file path (TXT only): ").strip()
            try:
                with open(path, 'r', encoding='utf-8') as f:
                    text = f.read().strip()
                if text:
                    return text
                else:
                    print("Error: Empty file. Try again.")
            except FileNotFoundError:
                print("Error: File not found. Try again.")
            except Exception as e:
                print(f"Error: {e}. Try again.")
        else:
            print("Invalid choice. Enter 1 or 2.")

def extract_keywords(text):
    """
    Clean text and extract unique keywords (words longer than 2 chars).
    """
    # Lowercase and remove punctuation
    text = text.lower()
    text = re.sub(f"[{re.escape(string.punctuation)}]", " ", text)
    # Split into words, filter short/common ones
    words = text.split()
    stopwords = {"the", "and", "to", "of", "in", "a", "an", "for", "with", "on", "at", "by"}  # Basic stopwords
    keywords = {word for word in words if len(word) > 2 and word not in stopwords}
    return keywords

def analyze_match(resume_kws, job_kws):
    """
    Compute common keywords, missing ones, and match score.
    """
    if not job_kws:
        return set(), set(), 0.0
    common = resume_kws.intersection(job_kws)
    missing = job_kws - resume_kws
    score = (len(common) / len(job_kws)) * 100
    return common, missing, score

def display_results(common, missing, score):
    """
    Print results in a nice format.
    """
    print(f"\nMatch Score: {score:.1f}%")

    # Prepare table data
    table = [
        ["Matched Keywords", ", ".join(sorted(common)) or "None"],
        ["Missing Keywords (Add these!)", ", ".join(sorted(missing)) or "None"]
    ]
    print(tabulate(table, headers=["Category", "Keywords"], tablefmt="grid"))
    if missing:
        print("\nSuggestion: Incorporate missing keywords into your skills or experience sections.")

if __name__ == "__main__":
    main()
