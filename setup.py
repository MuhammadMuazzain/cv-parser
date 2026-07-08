"""
Setup script for cv-parser package.
"""
from setuptools import setup, find_packages
import pathlib

here = pathlib.Path(__file__).parent.resolve()
long_description = (
    (here / "README.md").read_text(encoding="utf-8")
    if (here / "README.md").exists()
    else ""
)

install_requires = [
    "pdfplumber>=0.10.0",
    "python-docx>=1.0.0",
    "python-dateutil>=2.8.0",
    "phonenumbers>=8.13.0",
    "chardet>=5.0.0",
]

extras_require = {
    "ocr": [
        "pytesseract>=0.3.10",
        "Pillow>=9.0.0",
    ],
    "ml": [
        "spacy>=3.5.0",
        "scikit-learn>=1.2.0",
        "numpy>=1.21.0",
    ],
    "anthropic": [
        "anthropic>=0.18.0",
    ],
    "openai": [
        "openai>=1.0.0",
    ],
    "llm": [
        "anthropic>=0.18.0",
        "openai>=1.0.0",
    ],
    "dev": [
        "pytest>=7.0.0",
        "pytest-cov>=4.0.0",
        "pytest-benchmark>=4.0.0",
        "black>=23.0.0",
        "flake8>=6.0.0",
        "mypy>=1.0.0",
    ],
    "all": [
        "pytesseract>=0.3.10",
        "Pillow>=9.0.0",
        "spacy>=3.5.0",
        "scikit-learn>=1.2.0",
        "numpy>=1.21.0",
        "anthropic>=0.18.0",
        "openai>=1.0.0",
    ],
}

setup(
    name="cv-parser",
    version="1.0.0",
    author="Muhammad Muazzain",
    author_email="muhammadmuazzain07@gmail.com",
    description=(
        "AI-assisted CV parsing and formatting service for recruitment agencies, "
        "with privacy-first data protection"
    ),
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/MuhammadMuazzain/cv-parser",
    project_urls={
        "Bug Reports": "https://github.com/MuhammadMuazzain/cv-parser/issues",
        "Source": "https://github.com/MuhammadMuazzain/cv-parser",
        "Documentation": "https://github.com/MuhammadMuazzain/cv-parser#readme",
    },
    packages=find_packages(exclude=["tests*", "examples*", "docs*"]),
    package_data={
        "pyresume": ["data/*.json"],
    },
    include_package_data=True,
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Office/Business",
        "Topic :: Text Processing :: General",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.9",
    install_requires=install_requires,
    extras_require=extras_require,
    keywords=(
        "cv resume parser formatting recruitment agency ai llm gdpr privacy "
        "data-protection pdf docx"
    ),
    zip_safe=False,
    platforms=["any"],
    license="MIT",
)
