# Usage Guide

## Agency formatting pipeline

Recommended path for recruitment teams:

1. Ingest CV (PDF / DOCX / TXT)
2. Parse locally into structured fields
3. Apply privacy policy (no raw retention by default)
4. Render agency template (Markdown / plain text)

```python
from pyresume import CVFormattingService, FormatOptions, PrivacyPolicy

service = CVFormattingService(
    privacy=PrivacyPolicy(
        store_raw_text=False,
        allow_external_llm=False,
        retention_days=30,
        lawful_basis="legitimate_interests",
        purposes=["recruitment_formatting", "agency_client_submission"],
    ),
    format_options=FormatOptions(
        template="agency_standard",
        agency_header="Confidential candidate pack",
    ),
)

result = service.process_file("candidate_cv.pdf")
open("pack.md", "w", encoding="utf-8").write(result.markdown)
print(service.compliance_report())
```

## Templates

- `agency_standard` — full client submission pack
- `compact` — short screening summary
- `executive` — summary-led senior pack

## AI enhancement (opt-in)

```python
from pyresume import CVFormattingService, PrivacyPolicy

service = CVFormattingService(
    privacy=PrivacyPolicy(allow_external_llm=True, lawful_basis="consent"),
    use_ai=True,
    ai_provider="local",  # prefer local for zero-egress
)
```

Cloud providers (`openai`, `anthropic`) transmit CV text externally. Prefer `local` for sensitive deployments.

## Data protection helpers

```python
from pyresume import DataProtectionGuard, recommend_secure_defaults

guard = DataProtectionGuard(recommend_secure_defaults())
inventory = guard.inventory_pii(open("notes.txt", encoding="utf-8").read())
redacted = guard.redact_text("Email me at person@example.com")
print(inventory, redacted)
print(guard.audit_log())
```

## Batch processing

See `examples/batch_processing.py` for directory walks and simple export reports.

## Supported formats

| Format | Notes |
|--------|--------|
| PDF | via pdfplumber |
| DOCX | via python-docx |
| TXT | built-in |
