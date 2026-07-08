#!/usr/bin/env python3
"""
AI-enhanced CV parsing examples (optional).

External LLM calls send candidate text to a third party unless you use a local model.
Only enable with a documented lawful basis and appropriate contracts (e.g. DPA).
"""

from pyresume import IntelligentResumeParser, DataProtectionGuard, PrivacyPolicy


SAMPLE_CV = """
Sam Okonkwo | Talent Systems Engineer
sam.okonkwo@email.com · London, UK

SUMMARY
Engineer focused on hiring tooling, CV pipelines, and secure handling of
candidate personal data for recruitment operations.

PROFESSIONAL EXPERIENCE

Meridian Talent Tech — Senior Engineer
March 2022 - Present
• Built CV intake services processing PDF and DOCX at scale
• Added privacy controls: retention limits, redaction, audit events
• Integrated optional local LLM parsing for complex layouts

EDUCATION
MSc Computer Science — University College London, 2021

SKILLS
Python, NLP, FastAPI, PostgreSQL, Docker, GDPR engineering
"""


def example_regex_fallback():
    """Works offline — no API keys required."""
    print("=== Local regex parsing (no external AI) ===\n")
    parser = IntelligentResumeParser(use_llm=False)
    resume = parser.parse_text(SAMPLE_CV)
    print(f"Name: {resume.contact_info.name}")
    print(f"Email: {resume.contact_info.email}")
    print(f"Roles: {len(resume.experience)}")
    print(f"Skills: {len(resume.skills)}")


def example_privacy_gate():
    """Show that cloud AI is blocked unless the privacy policy allows it."""
    print("\n=== Privacy gate for external AI ===\n")
    guard = DataProtectionGuard(PrivacyPolicy(allow_external_llm=False))
    try:
        guard.assert_llm_allowed()
    except PermissionError as exc:
        print(f"Blocked (expected): {exc}")


def example_with_openai_if_configured():
    """Only runs if OPENAI_API_KEY is set and you accept external processing."""
    import os

    print("\n=== Optional OpenAI parsing ===\n")
    if not os.environ.get("OPENAI_API_KEY"):
        print("Skipped — set OPENAI_API_KEY to try cloud AI parsing.")
        return

    policy = PrivacyPolicy(allow_external_llm=True, store_raw_text=False, lawful_basis="consent")
    guard = DataProtectionGuard(policy)
    guard.assert_llm_allowed()

    parser = IntelligentResumeParser(provider="openai", use_llm=True, fallback_to_regex=True)
    resume = parser.parse_text(SAMPLE_CV)
    print(f"Name: {resume.contact_info.name}")
    print(f"Experience entries: {len(resume.experience)}")
    print(f"Overall confidence: {resume.confidence_scores.get('overall', 0):.2%}")


if __name__ == "__main__":
    print("AI CV Parser — intelligent parsing examples\n")
    example_regex_fallback()
    example_privacy_gate()
    example_with_openai_if_configured()
