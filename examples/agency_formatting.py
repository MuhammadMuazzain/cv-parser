#!/usr/bin/env python3
"""
Agency CV formatting example — parse a candidate CV and produce a client-ready pack.
"""

from pyresume import (
    CVFormattingService,
    FormatOptions,
    PrivacyPolicy,
    recommend_secure_defaults,
)


SAMPLE_CV = """
Alex Rivera
alex.rivera@email.com | +1 (555) 234-5678 | London, UK
linkedin.com/in/alexrivera

PROFESSIONAL SUMMARY
Recruitment-focused product analyst with 6+ years supporting hiring operations
and talent platforms. Strong communicator with experience translating messy
candidate data into clean client submissions.

EXPERIENCE
Senior Talent Operations Analyst
Northbridge Recruitment, London
January 2021 - Present
• Standardised CV packs for 40+ client accounts
• Reduced formatting turnaround from 2 days to under 4 hours
• Introduced quality checks for personal-data redaction before client send

Talent Coordinator
BrightPath Staffing, Manchester
June 2018 - December 2020
• Managed high-volume CV intake across PDF and DOCX formats
• Coordinated interview scheduling for contract and permanent roles

EDUCATION
BSc Business Management — University of Leeds, 2018

SKILLS
CV formatting, ATS screening, stakeholder communication, Excel, Python, GDPR awareness
"""


def main():
    print("=== Recruitment agency CV formatting ===\n")

    # Secure defaults: local processing, no raw CV retention, no external AI
    service = CVFormattingService(
        privacy=recommend_secure_defaults(),
        format_options=FormatOptions(
            template="agency_standard",
            agency_header="Northbridge Recruitment — Confidential Candidate Pack",
        ),
    )

    formatted = service.process_text(SAMPLE_CV)

    print("--- Markdown pack ---\n")
    print(formatted.markdown)
    print("--- Compliance snapshot ---\n")
    report = service.compliance_report()
    for key, value in report["checklist"].items():
        print(f"  {key}: {value}")

    print("\n=== Opt-in AI path (disabled unless you set credentials + consent) ===")
    locked = PrivacyPolicy(allow_external_llm=False, store_raw_text=False)
    try:
        CVFormattingService(privacy=locked, use_ai=True)
    except PermissionError as exc:
        print(f"Blocked as expected: {exc}")


if __name__ == "__main__":
    main()
