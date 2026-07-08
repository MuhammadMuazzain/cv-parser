# Changelog

All notable changes to this project will be documented in this file.

## [1.0.0] - 2026-07-08

### Added
- **CVFormattingService** — end-to-end agency pipeline (parse → protect → format)
- **CVFormatter** — agency_standard, compact, and executive submission templates
- **DataProtectionGuard** — privacy policy, audit records, redaction, compliance checklist
- Secure defaults for recruitment processing (local-first, no raw CV retention by default)
- Optional AI parsing via OpenAI, Anthropic, or local LLM providers (explicit opt-in)
- Deterministic multi-format parsing for PDF, DOCX, and TXT
- Structured models for contact, experience, education, skills, projects, certifications
- Confidence scoring and batch-processing examples

### Focus
Built as a foundation for an AI CV formatting service aimed at recruitment agencies,
with emphasis on secure handling of candidate personal data.
