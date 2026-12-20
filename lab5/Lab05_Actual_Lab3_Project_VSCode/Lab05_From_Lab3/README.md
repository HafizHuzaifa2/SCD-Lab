# CSE-301 Lab 05 — Refactoring the Actual Lab 3 Project

## Source project
This submission uses the Python files from the uploaded `lab3 (2).zip`:
`admin.py`, `analysis.py`, `auth_service.py`, `demographics.py`, `location.py`,
`notification.py`, `product.py`, `report.py`, `review.py`, `sales_data.py`,
`task1.py`, and `user.py`.

- `before/`: exact original Python files extracted from Lab 3.
- `after/`: refactored versions of those same modules.
- `tests/`: unit tests.
- `reports/`: report instructions and output destinations.
- `screenshots/`: code evidence images also embedded in the Word report.

## Open in VS Code
1. Extract the ZIP and open this folder in VS Code.
2. Open Terminal → New Terminal.
3. Create a virtual environment: `py -m venv .venv`
4. Activate: `.venv\Scripts\Activate.ps1`
5. Install tools: `python -m pip install -r requirements.txt`
6. Run tests: `python -m unittest discover -s tests -v`
7. Run analysis: `powershell -ExecutionPolicy Bypass -File .\run_analysis.ps1`

## Individual commands
```powershell
python -m flake8 before
python -m pylint before
python -m mypy before
python -m bandit -r before

python -m flake8 after
python -m pylint after
python -m mypy after
python -m bandit -r after
```

## Main refactoring changes
- PEP 8 naming: camelCase methods changed to snake_case.
- Meaningful names: `id` changed to entity-specific IDs; `type` to `notification_type`.
- Type hints added to constructors and methods.
- Docstrings added to modules, classes, and key methods.
- Demonstrations moved into `main()` guards to prevent execution on import.
- Methods return useful values instead of printing from model methods.
- CSV handling uses `pathlib.Path` and UTF-8.
- Markdown heading parser simplified into a line-based implementation.
- Unit tests added for important behavior.

## Notes
The token is a placeholder for this educational lab, not production authentication.
The sales prediction remains the original illustrative `daily_sales + 5` rule.
PDF report generation remains a placeholder, matching the original project scope.
