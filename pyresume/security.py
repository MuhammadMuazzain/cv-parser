"""
Privacy controls and data-protection helpers for recruitment CV processing.

Designed for agency workflows where candidate data must stay local, be
minimally retained, and support GDPR / UK GDPR style obligations.
"""
from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Set

from .models.resume import Resume


# Common personal-data patterns (for redaction / inventory only)
_EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
_PHONE_RE = re.compile(
    r"(?:\+?\d{1,3}[\s\-.]?)?(?:\(?\d{2,4}\)?[\s\-.]?)?\d{3,4}[\s\-.]?\d{3,4}"
)
_NATIONAL_ID_HINTS = re.compile(
    r"\b(?:SSN|NINO|National\s*Insurance|Passport|ID\s*No\.?)\b[:\s#]*[A-Za-z0-9\-]+",
    re.IGNORECASE,
)


@dataclass
class PrivacyPolicy:
    """Configurable data-protection policy for CV processing."""

    store_raw_text: bool = False
    allow_external_llm: bool = False
    redact_contact_in_exports: bool = False
    hash_identifiers: bool = True
    retention_days: int = 30
    purposes: List[str] = field(
        default_factory=lambda: [
            "recruitment_formatting",
            "agency_client_submission",
        ]
    )
    lawful_basis: str = "legitimate_interests"  # or "consent"
    data_controller: str = "Recruitment Agency (configure per deployment)"


@dataclass
class ProcessingRecord:
    """Audit-friendly record of a single CV processing event (no raw CV)."""

    event_id: str
    timestamp: str
    action: str
    file_hash: Optional[str] = None
    fields_extracted: List[str] = field(default_factory=list)
    external_llm_used: bool = False
    policy_snapshot: Dict[str, Any] = field(default_factory=dict)


class DataProtectionGuard:
    """
    Enforces privacy defaults for CV parsing and formatting pipelines.

    - Prefer on-device / local processing
    - Strip or hash identifiers when exporting
    - Produce lightweight processing records for compliance evidence
    """

    def __init__(self, policy: Optional[PrivacyPolicy] = None):
        self.policy = policy or PrivacyPolicy()
        self._audit_log: List[ProcessingRecord] = []

    @staticmethod
    def fingerprint_file_bytes(data: bytes) -> str:
        """SHA-256 fingerprint for audit trails without storing file content."""
        return hashlib.sha256(data).hexdigest()

    @staticmethod
    def fingerprint_text(text: str) -> str:
        return hashlib.sha256(text.encode("utf-8", errors="replace")).hexdigest()

    def sanitize_resume(self, resume: Resume) -> Resume:
        """Apply policy to a parsed resume (mutates a shallow copy of fields)."""
        if not self.policy.store_raw_text:
            resume.raw_text = None

        if self.policy.redact_contact_in_exports:
            ci = resume.contact_info
            if ci.email and self.policy.hash_identifiers:
                ci.email = self._hash_token(ci.email)
            elif ci.email:
                ci.email = "[REDACTED]"
            if ci.phone and self.policy.hash_identifiers:
                ci.phone = self._hash_token(ci.phone)
            elif ci.phone:
                ci.phone = "[REDACTED]"
            if ci.address:
                ci.address = "[REDACTED]"

        resume.extraction_metadata = {
            **(resume.extraction_metadata or {}),
            "privacy": {
                "raw_text_retained": bool(resume.raw_text),
                "external_llm_allowed": self.policy.allow_external_llm,
                "retention_days": self.policy.retention_days,
                "lawful_basis": self.policy.lawful_basis,
                "processed_at": datetime.now(timezone.utc).isoformat(),
            },
        }
        return resume

    def assert_llm_allowed(self) -> None:
        """Raise if an external LLM call would violate the active policy."""
        if not self.policy.allow_external_llm:
            raise PermissionError(
                "External LLM processing is disabled by the active privacy policy. "
                "Enable only with explicit candidate consent and a signed DPA."
            )

    def inventory_pii(self, text: str) -> Dict[str, int]:
        """Count likely personal-data occurrences in free text (inventory aid)."""
        return {
            "emails": len(_EMAIL_RE.findall(text or "")),
            "phones": len(_PHONE_RE.findall(text or "")),
            "id_hints": len(_NATIONAL_ID_HINTS.findall(text or "")),
        }

    def redact_text(self, text: str) -> str:
        """Redact common contact identifiers from free text."""
        if not text:
            return text
        out = _EMAIL_RE.sub("[EMAIL_REDACTED]", text)
        out = _NATIONAL_ID_HINTS.sub("[ID_REDACTED]", out)
        out = _PHONE_RE.sub("[PHONE_REDACTED]", out)
        return out

    def record_processing(
        self,
        action: str,
        *,
        file_hash: Optional[str] = None,
        fields_extracted: Optional[List[str]] = None,
        external_llm_used: bool = False,
    ) -> ProcessingRecord:
        """Append a privacy-safe processing record (no CV body stored)."""
        if external_llm_used:
            self.assert_llm_allowed()

        event_id = hashlib.sha256(
            f"{action}:{file_hash}:{datetime.now(timezone.utc).isoformat()}".encode()
        ).hexdigest()[:16]

        record = ProcessingRecord(
            event_id=event_id,
            timestamp=datetime.now(timezone.utc).isoformat(),
            action=action,
            file_hash=file_hash,
            fields_extracted=fields_extracted or [],
            external_llm_used=external_llm_used,
            policy_snapshot={
                "store_raw_text": self.policy.store_raw_text,
                "allow_external_llm": self.policy.allow_external_llm,
                "retention_days": self.policy.retention_days,
                "lawful_basis": self.policy.lawful_basis,
                "purposes": list(self.policy.purposes),
            },
        )
        self._audit_log.append(record)
        return record

    def audit_log(self) -> List[Dict[str, Any]]:
        """Return audit records as plain dicts for export / SIEM."""
        return [
            {
                "event_id": r.event_id,
                "timestamp": r.timestamp,
                "action": r.action,
                "file_hash": r.file_hash,
                "fields_extracted": r.fields_extracted,
                "external_llm_used": r.external_llm_used,
                "policy_snapshot": r.policy_snapshot,
            }
            for r in self._audit_log
        ]

    def compliance_checklist(self) -> Dict[str, bool]:
        """High-level checklist agencies can map to GDPR / UK GDPR controls."""
        return {
            "local_processing_default": not self.policy.allow_external_llm,
            "raw_cv_not_retained_by_default": not self.policy.store_raw_text,
            "retention_limit_configured": self.policy.retention_days > 0,
            "processing_purpose_documented": len(self.policy.purposes) > 0,
            "lawful_basis_documented": bool(self.policy.lawful_basis),
            "audit_trail_available": True,
            "identifier_hashing_available": self.policy.hash_identifiers,
        }

    @staticmethod
    def _hash_token(value: str) -> str:
        digest = hashlib.sha256(value.strip().lower().encode()).hexdigest()
        return f"hash:{digest[:12]}"


def recommend_secure_defaults() -> PrivacyPolicy:
    """Recommended defaults for recruitment agencies handling candidate CVs."""
    return PrivacyPolicy(
        store_raw_text=False,
        allow_external_llm=False,
        redact_contact_in_exports=False,
        hash_identifiers=True,
        retention_days=30,
        purposes=["recruitment_formatting", "agency_client_submission"],
        lawful_basis="legitimate_interests",
    )
