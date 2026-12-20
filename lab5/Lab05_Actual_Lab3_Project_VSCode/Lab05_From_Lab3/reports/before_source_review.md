# Before Code Review — Findings from supplied Lab 3 ZIP

These are source-inspection findings, not claimed Flake8/Pylint/Mypy/Bandit
command output.

- `admin.py`: camelCase method names and demonstration code runs at import time.
- `analysis.py`: constructor parameter `id` shadows a Python built-in; camelCase methods; print-oriented model methods.
- `auth_service.py`: camelCase method names; token is a hard-coded educational placeholder.
- `demographics.py`, `location.py`, `product.py`, `review.py`, `sales_data.py`: `id` parameter naming and camelCase method names; missing type hints/docstrings.
- `notification.py`: parameter named `type` shadows a built-in; camelCase `markAsRead`.
- `report.py`: generic file handle name and no explicit encoding; `format` shadows a built-in; demo code runs on import.
- `task1.py`: manual character-by-character parser with mutable string concatenation and no type hints/docstrings.
- Most modules execute sample code immediately when imported, which makes reuse and unit testing harder.
- `admin.py` imports `User` as a top-level module, which is fragile when treated as a package.

Bandit review: the supplied Lab 3 Python files do not contain `eval()` or
`subprocess(..., shell=True)`. Do not report those vulnerabilities as present
in this project. Run Bandit locally to confirm the actual findings.
