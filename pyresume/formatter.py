"""
CV / resume formatting for recruitment agency submission packs.

Takes structured resume data and produces consistent, client-ready
plain-text and Markdown templates used when submitting candidates.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from typing import List, Optional

from .models.resume import Resume, Experience, Education, Skill


@dataclass
class FormatOptions:
    """Options controlling how agency CV packs are rendered."""

    template: str = "agency_standard"  # agency_standard | compact | executive
    include_summary: bool = True
    include_skills: bool = True
    include_projects: bool = True
    include_certifications: bool = True
    max_bullets_per_role: int = 6
    date_format: str = "%b %Y"
    agency_header: Optional[str] = None
    disclaimer: Optional[str] = (
        "Confidential — candidate data for authorised recruitment use only."
    )


@dataclass
class FormattedCV:
    """Rendered CV output plus lightweight metadata."""

    plain_text: str
    markdown: str
    template: str
    sections_included: List[str] = field(default_factory=list)


class CVFormatter:
    """
    Formats parsed resume structures into standardised agency CV packs.

    Intended for recruitment agencies that need consistent presentation
    across diverse candidate source formats (PDF, DOCX, TXT).
    """

    def __init__(self, options: Optional[FormatOptions] = None):
        self.options = options or FormatOptions()

    def format(self, resume: Resume) -> FormattedCV:
        template = (self.options.template or "agency_standard").lower()
        if template == "compact":
            return self._format_compact(resume)
        if template == "executive":
            return self._format_executive(resume)
        return self._format_agency_standard(resume)

    def _format_agency_standard(self, resume: Resume) -> FormattedCV:
        sections: List[str] = []
        md_parts: List[str] = []
        txt_parts: List[str] = []

        if self.options.agency_header:
            md_parts.append(f"*{self.options.agency_header}*\n")
            txt_parts.append(self.options.agency_header)
            txt_parts.append("")

        # Header / contact
        name = resume.contact_info.name or "Candidate"
        md_parts.append(f"# {name}\n")
        txt_parts.append(name.upper())
        txt_parts.append("=" * len(name))

        contact_bits = self._contact_line(resume)
        if contact_bits:
            md_parts.append(f"{contact_bits}\n")
            txt_parts.append(contact_bits)
            sections.append("contact")

        txt_parts.append("")

        if self.options.include_summary and resume.summary:
            md_parts.append("## Professional Summary\n")
            md_parts.append(f"{resume.summary.strip()}\n")
            txt_parts.append("PROFESSIONAL SUMMARY")
            txt_parts.append(resume.summary.strip())
            txt_parts.append("")
            sections.append("summary")

        if resume.experience:
            md_parts.append("## Experience\n")
            txt_parts.append("EXPERIENCE")
            txt_parts.append("-" * 10)
            for exp in resume.experience:
                md_parts.append(self._experience_md(exp))
                txt_parts.extend(self._experience_txt(exp))
            sections.append("experience")

        if resume.education:
            md_parts.append("## Education\n")
            txt_parts.append("EDUCATION")
            txt_parts.append("-" * 9)
            for edu in resume.education:
                md_parts.append(self._education_md(edu))
                txt_parts.extend(self._education_txt(edu))
            sections.append("education")

        if self.options.include_skills and resume.skills:
            md_parts.append("## Skills\n")
            skills_line = self._skills_line(resume.skills)
            md_parts.append(f"{skills_line}\n")
            txt_parts.append("SKILLS")
            txt_parts.append(skills_line)
            txt_parts.append("")
            sections.append("skills")

        if self.options.include_projects and resume.projects:
            md_parts.append("## Projects\n")
            txt_parts.append("PROJECTS")
            for proj in resume.projects:
                title = proj.name or "Project"
                desc = (proj.description or "").strip()
                tech = ", ".join(proj.technologies) if proj.technologies else ""
                md_parts.append(f"**{title}**"
                                + (f" — {tech}" if tech else "")
                                + (f"\n{desc}\n" if desc else "\n"))
                txt_parts.append(f"- {title}" + (f" ({tech})" if tech else ""))
                if desc:
                    txt_parts.append(f"  {desc}")
            txt_parts.append("")
            sections.append("projects")

        if self.options.include_certifications and resume.certifications:
            md_parts.append("## Certifications\n")
            txt_parts.append("CERTIFICATIONS")
            for cert in resume.certifications:
                line = cert.name or "Certification"
                if cert.issuer:
                    line += f" — {cert.issuer}"
                md_parts.append(f"- {line}")
                txt_parts.append(f"- {line}")
            md_parts.append("")
            txt_parts.append("")
            sections.append("certifications")

        if resume.languages:
            md_parts.append("## Languages\n")
            langs = ", ".join(resume.languages)
            md_parts.append(f"{langs}\n")
            txt_parts.append("LANGUAGES")
            txt_parts.append(langs)
            txt_parts.append("")
            sections.append("languages")

        if self.options.disclaimer:
            md_parts.append(f"\n---\n_{self.options.disclaimer}_")
            txt_parts.append(self.options.disclaimer)

        return FormattedCV(
            plain_text="\n".join(txt_parts).strip() + "\n",
            markdown="\n".join(md_parts).strip() + "\n",
            template="agency_standard",
            sections_included=sections,
        )

    def _format_compact(self, resume: Resume) -> FormattedCV:
        opts = FormatOptions(
            template="compact",
            include_summary=False,
            include_projects=False,
            include_certifications=False,
            max_bullets_per_role=3,
            agency_header=self.options.agency_header,
            disclaimer=self.options.disclaimer,
        )
        return CVFormatter(opts)._format_agency_standard(resume)

    def _format_executive(self, resume: Resume) -> FormattedCV:
        # Prefer summary + fewer bullets for senior submissions
        opts = FormatOptions(
            template="executive",
            include_summary=True,
            include_skills=True,
            include_projects=False,
            include_certifications=True,
            max_bullets_per_role=4,
            agency_header=self.options.agency_header,
            disclaimer=self.options.disclaimer,
        )
        result = CVFormatter(opts)._format_agency_standard(resume)
        result.template = "executive"
        return result

    def _contact_line(self, resume: Resume) -> str:
        ci = resume.contact_info
        parts = [p for p in [ci.email, ci.phone, ci.address, ci.linkedin, ci.website] if p]
        return " | ".join(parts)

    def _fmt_date(self, value: Optional[date]) -> str:
        if value is None:
            return ""
        try:
            return value.strftime(self.options.date_format)
        except (ValueError, TypeError):
            return str(value)

    def _date_range(self, start: Optional[date], end: Optional[date], current: bool) -> str:
        left = self._fmt_date(start) or "N/A"
        if current or (start and not end):
            right = "Present"
        else:
            right = self._fmt_date(end) or "N/A"
        return f"{left} – {right}"

    def _experience_md(self, exp: Experience) -> str:
        title = exp.title or "Role"
        company = exp.company or "Company"
        dates = self._date_range(exp.start_date, exp.end_date, exp.current)
        loc = f" · {exp.location}" if exp.location else ""
        lines = [f"### {title} — {company}", f"*{dates}{loc}*", ""]
        bullets = exp.responsibilities or []
        if not bullets and exp.description:
            bullets = [b.strip() for b in exp.description.split("\n") if b.strip()]
        for bullet in bullets[: self.options.max_bullets_per_role]:
            clean = bullet.lstrip("•-* ").strip()
            if clean:
                lines.append(f"- {clean}")
        lines.append("")
        return "\n".join(lines)

    def _experience_txt(self, exp: Experience) -> List[str]:
        title = exp.title or "Role"
        company = exp.company or "Company"
        dates = self._date_range(exp.start_date, exp.end_date, exp.current)
        lines = [f"{title} — {company}", dates]
        if exp.location:
            lines.append(exp.location)
        bullets = exp.responsibilities or []
        if not bullets and exp.description:
            bullets = [b.strip() for b in exp.description.split("\n") if b.strip()]
        for bullet in bullets[: self.options.max_bullets_per_role]:
            clean = bullet.lstrip("•-* ").strip()
            if clean:
                lines.append(f"  • {clean}")
        lines.append("")
        return lines

    def _education_md(self, edu: Education) -> str:
        degree = edu.degree or "Qualification"
        school = edu.institution or "Institution"
        when = self._fmt_date(edu.graduation_date)
        extra = []
        if edu.major:
            extra.append(edu.major)
        if edu.gpa:
            extra.append(f"GPA {edu.gpa}")
        suffix = f" — {', '.join(extra)}" if extra else ""
        date_bit = f" ({when})" if when else ""
        return f"- **{degree}**, {school}{date_bit}{suffix}\n"

    def _education_txt(self, edu: Education) -> List[str]:
        degree = edu.degree or "Qualification"
        school = edu.institution or "Institution"
        when = self._fmt_date(edu.graduation_date)
        line = f"- {degree}, {school}"
        if when:
            line += f" ({when})"
        lines = [line]
        if edu.major or edu.gpa:
            detail = ", ".join(x for x in [edu.major, f"GPA {edu.gpa}" if edu.gpa else None] if x)
            lines.append(f"  {detail}")
        lines.append("")
        return lines

    def _skills_line(self, skills: List[Skill]) -> str:
        # Prefer category grouping when available
        by_cat = {}
        uncategorised: List[str] = []
        for skill in skills:
            if skill.category:
                by_cat.setdefault(skill.category, []).append(skill.name)
            else:
                uncategorised.append(skill.name)
        chunks = []
        for cat, names in by_cat.items():
            chunks.append(f"**{cat.title()}**: {', '.join(names)}")
        if uncategorised:
            chunks.append(", ".join(uncategorised) if not chunks else f"**Other**: {', '.join(uncategorised)}")
        if chunks and by_cat:
            return "\n".join(f"- {c}" for c in chunks) + "\n"
        return ", ".join(s.name for s in skills) + "\n"
