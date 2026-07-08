# Getting Started

Build a privacy-aware CV formatting flow for recruitment agencies in a few minutes.

## Install

```bash
git clone https://github.com/MuhammadMuazzain/cv-parser.git
cd cv-parser
pip install -e .
```

Optional AI extras:

```bash
pip install -e ".[llm]"
```

## Parse a CV

```python
from pyresume import ResumeParser

parser = ResumeParser()
resume = parser.parse("candidate.pdf")
print(resume.contact_info.name)
print(resume.get_years_experience())
```

## Format for agency submission

```python
from pyresume import CVFormattingService, FormatOptions

service = CVFormattingService(
    format_options=FormatOptions(template="agency_standard")
)
pack = service.process_file("candidate.pdf")
print(pack.markdown)
```

## Privacy defaults

```python
from pyresume import recommend_secure_defaults, DataProtectionGuard

guard = DataProtectionGuard(recommend_secure_defaults())
print(guard.compliance_checklist())
```

External LLM calls are off unless you set `allow_external_llm=True` on the privacy policy.

## Next

- [README](../README.md) — product overview
- [API Reference](API_REFERENCE.md) — public classes
- `examples/agency_formatting.py` — end-to-end demo
