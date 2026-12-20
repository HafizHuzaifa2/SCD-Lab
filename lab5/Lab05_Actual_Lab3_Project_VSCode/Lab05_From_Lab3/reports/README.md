# Static analysis reports

`before/` contains the original Lab 3 source. `after/` contains refactored files.

**No fabricated tool output is included.** The four third-party tools were not
available in the file-generation runtime. Install requirements and run
`run_analysis.ps1` to create genuine machine-generated reports locally.

Commands:
- `python -m flake8 before`
- `python -m pylint before`
- `python -m mypy before`
- `python -m bandit -r before`
- Repeat the commands with `after`.
