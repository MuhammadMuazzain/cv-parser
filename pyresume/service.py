"""
End-to-end CV formatting service for recruitment agencies.

Combines parsing, optional AI enhancement, privacy controls, and
standardised CV output into a single agency-oriented API.
"""
from __future__ import annotations

from pathlib import Path
from typing import Optional, Union

from .parser import ResumeParser
from .formatter import CVFormatter, FormatOptions, FormattedCV
from .security import (
    DataProtectionGuard,
    PrivacyPolicy,
    recommend_secure_defaults,
)
from .models.resume import Resume


class CVFormattingService:
    """
    Privacy-aware CV formatting service for recruitment agencies.

    Flow:
      1. Parse candidate CV (PDF / DOCX / TXT) locally
      2. Optionally enhance with AI (disabled by default for data protection)
      3. Apply privacy policy (no raw retention by default)
      4. Render a consistent agency-ready CV pack
    """

    def __init__(
        self,
        privacy: Optional[Union[PrivacyPolicy, DataProtectionGuard]] = None,
        format_options: Optional[FormatOptions] = None,
        use_ai: bool = False,
        ai_provider: Optional[str] = None,
        **ai_kwargs,
    ):
        if isinstance(privacy, DataProtectionGuard):
            self.guard = privacy
        else:
            self.guard = DataProtectionGuard(privacy or recommend_secure_defaults())

        self.formatter = CVFormatter(format_options or FormatOptions())
        self.regex_parser = ResumeParser()
        self.use_ai = use_ai
        self._ai_parser = None

        # AI off by default — requires allow_external_llm=True on the privacy policy
        if use_ai:
            self.guard.assert_llm_allowed()
            from .intelligent_parser import IntelligentResumeParser

            self._ai_parser = IntelligentResumeParser(
                provider=ai_provider or "openai",
                use_llm=True,
                fallback_to_regex=True,
                **ai_kwargs,
            )

    def process_file(
        self,
        file_path: str,
        *,
        job_description: Optional[str] = None,
    ) -> FormattedCV:
        """Parse a CV file and return a formatted agency pack."""
        path = Path(file_path)
        file_hash = None
        if path.exists():
            file_hash = self.guard.fingerprint_file_bytes(path.read_bytes())

        resume = self._parse(file_path, job_description=job_description)
        resume = self.guard.sanitize_resume(resume)

        fields = [s for s in [
            "contact" if resume.contact_info.name or resume.contact_info.email else None,
            "experience" if resume.experience else None,
            "education" if resume.education else None,
            "skills" if resume.skills else None,
            "summary" if resume.summary else None,
        ] if s]

        self.guard.record_processing(
            action="format_cv_file",
            file_hash=file_hash,
            fields_extracted=fields,
            external_llm_used=bool(self.use_ai and self._ai_parser),
        )
        return self.formatter.format(resume)

    def process_text(self, text: str, *, job_description: Optional[str] = None) -> FormattedCV:
        """Parse CV text and return a formatted agency pack."""
        text_hash = self.guard.fingerprint_text(text)
        resume = self._parse_text(text, job_description=job_description)
        resume = self.guard.sanitize_resume(resume)
        self.guard.record_processing(
            action="format_cv_text",
            file_hash=text_hash,
            fields_extracted=["text"],
            external_llm_used=bool(self.use_ai and self._ai_parser),
        )
        return self.formatter.format(resume)

    def parse_only(self, file_path: str) -> Resume:
        """Parse without formatting — still applies privacy sanitisation."""
        resume = self._parse(file_path)
        return self.guard.sanitize_resume(resume)

    def compliance_report(self) -> dict:
        """Return privacy / data-protection readiness for this service instance."""
        return {
            "checklist": self.guard.compliance_checklist(),
            "policy": {
                "store_raw_text": self.guard.policy.store_raw_text,
                "allow_external_llm": self.guard.policy.allow_external_llm,
                "retention_days": self.guard.policy.retention_days,
                "lawful_basis": self.guard.policy.lawful_basis,
                "purposes": list(self.guard.policy.purposes),
            },
            "audit_events": len(self.guard.audit_log()),
        }

    def _parse(self, file_path: str, job_description: Optional[str] = None) -> Resume:
        if self._ai_parser is not None:
            return self._ai_parser.parse(file_path, job_description=job_description)
        return self.regex_parser.parse(file_path)

    def _parse_text(self, text: str, job_description: Optional[str] = None) -> Resume:
        if self._ai_parser is not None:
            return self._ai_parser.parse_text(text, job_description=job_description)
        return self.regex_parser.parse_text(text)
