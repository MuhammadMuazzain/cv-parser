# CV Parser

**AI-assisted CV formatting for recruitment agencies — built with privacy and data protection in mind.**

Parse candidate CVs (PDF, DOCX, TXT), structure the data, and produce consistent client-ready formats — with local-first processing and controls aligned to GDPR / UK GDPR style obligations.

Author: **Muhammad Muazzain** · [muhammadmuazzain07@gmail.com](mailto:muhammadmuazzain07@gmail.com)

---

## Why this project exists

Recruitment agencies receive CVs in every layout imaginable. Before a candidate is submitted to a client, those CVs need to be:

1. **Understood accurately** — contact, experience, education, skills
2. **Reformatted consistently** — agency-standard packs clients trust
3. **Handled securely** — personal data minimised, audited, and kept local where possible

This repository is a working foundation for that service: deterministic parsing, optional AI enhancement (opt-in), standardised formatting templates, and a data-protection layer designed for agency workflows.

## Features that map to agency needs

| Need | How this project addresses it |
|------|-------------------------------|
| CV formatting service | `CVFormattingService` + `CVFormatter` (agency / compact / executive templates) |
| AI technology | Optional LLM parsing (`IntelligentResumeParser` — OpenAI, Anthropic, or local models) |
| Secure CVs | Local-first pipeline; raw CV text not retained by default |
| Data protection / compliance | `DataProtectionGuard`, privacy policy, audit records, compliance checklist |
| Multi-format intake | PDF, DOCX, and plain text extractors |

## Quick start

### Install

```bash
git clone https://github.com/MuhammadMuazzain/cv-parser.git
cd cv-parser
pip install -e .
```

Optional AI support:

```bash
pip install -e ".[llm]"
```

### Format a CV for agency submission (recommended)

```python
from pyresume import CVFormattingService, FormatOptions

service = CVFormattingService(
    format_options=FormatOptions(
        template="agency_standard",
        agency_header="Confidential candidate pack",
    )
)

result = service.process_file("candidate_cv.pdf")

print(result.markdown)      # client-ready Markdown
print(result.plain_text)    # plain-text pack
print(service.compliance_report())
```

### Parse structured data only

```python
from pyresume import ResumeParser

parser = ResumeParser()
resume = parser.parse("candidate_cv.pdf")

print(resume.contact_info.name)
print(resume.get_years_experience())
for job in resume.experience:
    print(f"{job.title} @ {job.company}")
```

### Optional AI-enhanced parsing

External AI is **off by default**. Enable only with a clear lawful basis (e.g. consent) and appropriate contracts (DPA):

```python
from pyresume import CVFormattingService, PrivacyPolicy

policy = PrivacyPolicy(
    store_raw_text=False,
    allow_external_llm=True,  # explicit opt-in
    retention_days=30,
    lawful_basis="consent",
)

service = CVFormattingService(
    privacy=policy,
    use_ai=True,
    ai_provider="openai",  # or "anthropic" / "local"
)

formatted = service.process_file("candidate_cv.pdf")
```

For fully air-gapped AI, use a **local** provider (e.g. Ollama) so candidate data never leaves your network.

## Privacy & data protection

Defaults are intentionally conservative for recruitment data:

- Raw CV body **not stored** after processing
- External LLM calls **blocked** unless explicitly allowed
- File fingerprints (hashes) for audit — not the CV contents
- Processing records for accountability
- Checklist helpers for GDPR / UK GDPR style controls (purpose, retention, lawful basis)

```python
from pyresume import DataProtectionGuard, recommend_secure_defaults

guard = DataProtectionGuard(recommend_secure_defaults())
print(guard.compliance_checklist())
# redact free text for safer logs / previews
safe = guard.redact_text(open("notes.txt").read())
```

Configure retention, purposes, and lawful basis per deployment to match your agency’s policies and DPO guidance.

## Architecture

```
pyresume/
├── service.py            # End-to-end agency CV formatting service
├── formatter.py          # Agency / compact / executive CV templates
├── security.py           # Privacy policy, audit, redaction, compliance helpers
├── parser.py             # Deterministic (regex / pattern) parser
├── intelligent_parser.py # Optional AI-enhanced parsing
├── models/               # Structured resume data models
├── extractors/           # PDF, DOCX, TXT text extraction
├── providers/            # OpenAI, Anthropic, local LLM providers
├── utils/                # Dates, phones, section patterns
└── data/                 # Skill categories
```

## Formatting templates

| Template | Best for |
|----------|----------|
| `agency_standard` | Default client submission packs |
| `compact` | Quick screening summaries |
| `executive` | Senior / leadership CVs (emphasis on summary) |

## Examples

```bash
python examples/basic_usage.py
python examples/agency_formatting.py
python examples/batch_processing.py
python examples/intelligent_parser_example.py   # requires LLM credentials if using cloud AI
```

## Development

```bash
pip install -e ".[dev]"
pytest
```

## Roadmap (agency product direction)

- [ ] REST API wrapper for internal agency tools
- [ ] Batch formatting queues with retention TTL
- [ ] Client-branded Word/PDF export templates
- [ ] Role-based access and encryption-at-rest options
- [ ] Deeper local-model support for zero-egress AI formatting

## License

MIT — see [LICENSE](LICENSE).

## Contact

**Muhammad Muazzain**  
Email: [muhammadmuazzain07@gmail.com](mailto:muhammadmuazzain07@gmail.com)  
GitHub: [github.com/MuhammadMuazzain/cv-parser](https://github.com/MuhammadMuazzain/cv-parser)
