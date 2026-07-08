# API Reference

Public surface of the `pyresume` package used by this CV parsing / formatting project.

## CVFormattingService

End-to-end agency service: parse → privacy sanitise → format.

```python
from pyresume import CVFormattingService, FormatOptions

service = CVFormattingService(format_options=FormatOptions(template="agency_standard"))
formatted = service.process_file("cv.pdf")
formatted = service.process_text(raw_text)
resume = service.parse_only("cv.pdf")
report = service.compliance_report()
```

### Constructor

| Arg | Default | Description |
|-----|---------|-------------|
| `privacy` | secure defaults | `PrivacyPolicy` or `DataProtectionGuard` |
| `format_options` | `FormatOptions()` | Template and section toggles |
| `use_ai` | `False` | Enable LLM parsing (requires policy allow) |
| `ai_provider` | `None` | `"openai"`, `"anthropic"`, or `"local"` |

## CVFormatter / FormatOptions / FormattedCV

```python
from pyresume import CVFormatter, FormatOptions

formatter = CVFormatter(FormatOptions(template="compact", max_bullets_per_role=3))
pack = formatter.format(resume)
# pack.plain_text, pack.markdown, pack.sections_included
```

## DataProtectionGuard / PrivacyPolicy

```python
from pyresume import DataProtectionGuard, PrivacyPolicy, recommend_secure_defaults

policy = recommend_secure_defaults()
guard = DataProtectionGuard(policy)
guard.sanitize_resume(resume)
guard.record_processing(action="format_cv_file", file_hash="...")
guard.compliance_checklist()
guard.redact_text(text)
guard.inventory_pii(text)
guard.assert_llm_allowed()  # raises PermissionError if external AI disallowed
```

## ResumeParser

Deterministic multi-format parser.

```python
from pyresume import ResumeParser

parser = ResumeParser()
resume = parser.parse("file.pdf")
resume = parser.parse_text(text)
```

## IntelligentResumeParser

Optional AI parsing with regex fallback.

```python
from pyresume import IntelligentResumeParser

parser = IntelligentResumeParser(provider="openai", use_llm=True, fallback_to_regex=True)
resume = parser.parse("file.pdf")
resume = parser.parse_text(text)
```

## Models

`Resume`, `ContactInfo`, `Experience`, `Education`, `Skill`, `Project`, `Certification`

Useful helpers on `Resume`:

- `to_dict()`
- `get_contact_summary()`
- `get_years_experience()`

## Extractors & utilities

- `PDFExtractor`, `DOCXExtractor`, `TextExtractor`
- `DateParser`, `PhoneParser`, `ResumePatterns`
