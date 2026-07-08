"""
CV Parser — AI-assisted CV parsing and formatting for recruitment agencies.

Privacy-first toolkit to extract structured data from CVs and produce
consistent, client-ready formats with strong data-protection defaults.

Basic usage:
    from pyresume import CVFormattingService

    service = CVFormattingService()
    formatted = service.process_file("candidate_cv.pdf")
    print(formatted.markdown)
"""

__version__ = "1.0.0"
__author__ = "Muhammad Muazzain"
__email__ = "muhammadmuazzain07@gmail.com"

# Main exports
from .parser import ResumeParser
from .intelligent_parser import IntelligentResumeParser
from .formatter import CVFormatter, FormatOptions, FormattedCV
from .service import CVFormattingService
from .security import (
    DataProtectionGuard,
    PrivacyPolicy,
    ProcessingRecord,
    recommend_secure_defaults,
)
from .models.resume import (
    Resume,
    ContactInfo,
    Experience,
    Education,
    Skill,
    Project,
    Certification,
)

# Import providers if available
try:
    from .providers import registry
    from .providers.anthropic_provider import AnthropicProvider
    from .providers.openai_provider import OpenAIProvider
    from .providers.local_provider import LocalLLMProvider
except ImportError:
    pass

# Utility exports
from .utils.dates import DateParser
from .utils.phones import PhoneParser
from .utils.patterns import ResumePatterns

# Extractor exports
from .extractors.pdf import PDFExtractor
from .extractors.docx import DOCXExtractor
from .extractors.text import TextExtractor

__all__ = [
    # Main classes
    "ResumeParser",
    "IntelligentResumeParser",
    "CVFormatter",
    "FormatOptions",
    "FormattedCV",
    "CVFormattingService",
    # Privacy / compliance
    "DataProtectionGuard",
    "PrivacyPolicy",
    "ProcessingRecord",
    "recommend_secure_defaults",
    # Data models
    "Resume",
    "ContactInfo",
    "Experience",
    "Education",
    "Skill",
    "Project",
    "Certification",
    # Utilities
    "DateParser",
    "PhoneParser",
    "ResumePatterns",
    # Extractors
    "PDFExtractor",
    "DOCXExtractor",
    "TextExtractor",
    # Metadata
    "__version__",
    "__author__",
    "__email__",
]


def get_version():
    """Get the current version."""
    return __version__


def get_supported_formats():
    """Get list of supported file formats."""
    return [".pdf", ".docx", ".txt"]


def check_dependencies():
    """Check if optional dependencies are available."""
    dependencies = {
        "pdfplumber": False,
        "python-docx": False,
        "phonenumbers": False,
        "chardet": True,
        "pytesseract": False,
        "spacy": False,
    }

    try:
        import pdfplumber

        dependencies["pdfplumber"] = True
    except ImportError:
        pass

    try:
        import docx

        dependencies["python-docx"] = True
    except ImportError:
        pass

    try:
        import phonenumbers

        dependencies["phonenumbers"] = True
    except ImportError:
        pass

    try:
        import chardet

        dependencies["chardet"] = True
    except ImportError:
        dependencies["chardet"] = False

    try:
        import pytesseract

        dependencies["pytesseract"] = True
    except ImportError:
        pass

    try:
        import spacy

        dependencies["spacy"] = True
    except ImportError:
        pass

    return dependencies
