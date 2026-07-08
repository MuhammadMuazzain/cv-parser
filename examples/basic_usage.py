#!/usr/bin/env python3
"""
Basic usage example — parse a CV file or text and inspect structured fields.
"""

from pyresume import ResumeParser


SAMPLE = """
Jordan Lee
jordan.lee@email.com
(555) 987-6543

EXPERIENCE
Senior Software Engineer
Acme Systems, Remote
January 2020 - Present
• Led development of microservices architecture
• Mentored team of 5 junior developers

Education
BSc Computer Science, State University, 2018

Skills
Python, FastAPI, PostgreSQL, Docker
"""


def main():
    parser = ResumeParser()
    resume = parser.parse_text(SAMPLE)

    print("=== Basic CV Parsing ===")
    print(f"Contact: {resume.get_contact_summary()}")
    print(f"Years of experience: {resume.get_years_experience()}")
    print(f"Jobs: {len(resume.experience)}")
    print(f"Education entries: {len(resume.education)}")
    print(f"Skills: {len(resume.skills)}")

    if resume.experience:
        print("\n=== Experience ===")
        for exp in resume.experience:
            print(f"- {exp.title} at {exp.company}")

    if resume.skills:
        print("\n=== Skills ===")
        print(", ".join(s.name for s in resume.skills))

    # File-based parsing (uncomment when you have a local CV):
    # resume = parser.parse("path/to/candidate_cv.pdf")


if __name__ == "__main__":
    main()
