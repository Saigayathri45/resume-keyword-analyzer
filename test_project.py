from project import get_input_text, extract_keywords, analyze_match
import pytest
from io import StringIO
import sys

# Mock input for testing get_input_text (since it uses input())
def mock_input(mock_values):
    def _input(prompt=""):
        return mock_values.pop(0)
    return _input

def test_get_input_text_pasted(capsys, monkeypatch):
    mock_values = ["1", "I know Python and SQL.", ""]
    monkeypatch.setattr('builtins.input', mock_input(mock_values))
    result = get_input_text("resume")
    assert result == "I know Python and SQL."

def test_extract_keywords():
    text = "I am proficient in Python, Pandas, and data analysis."
    keywords = extract_keywords(text)
    expected = {"proficient", "python", "pandas", "data", "analysis"}
    assert keywords == expected

def test_extract_keywords_empty():
    keywords = extract_keywords("")
    assert keywords == set()

def test_analyze_match():
    resume_kws = {"python", "sql", "git", "pandas"}
    job_kws = {"python", "sql", "aws", "docker", "pandas"}
    common, missing, score = analyze_match(resume_kws, job_kws)
    assert common == {"python", "sql", "pandas"}
    assert missing == {"aws", "docker"}
    assert score == 60.0

def test_analyze_match_no_job_kws():
    common, missing, score = analyze_match({"python"}, set())
    assert common == set()
    assert missing == set()
    assert score == 0.0
