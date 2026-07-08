# Contributing

Thanks for your interest in improving this CV parsing and formatting toolkit.

## Setup

```bash
git clone https://github.com/MuhammadMuazzain/cv-parser.git
cd cv-parser
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS / Linux:
# source venv/bin/activate
pip install -e ".[dev]"
pytest
```

## Guidelines

- Prefer local / privacy-safe defaults when adding features that touch candidate data
- Do not log raw CV contents in examples or tests
- Add or update tests for new behaviour
- Keep public APIs typed and documented

## Contact

Muhammad Muazzain — muhammadmuazzain07@gmail.com
