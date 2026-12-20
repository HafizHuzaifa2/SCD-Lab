$ErrorActionPreference = "Continue"
New-Item -ItemType Directory -Force -Path reports | Out-Null
python -m flake8 after 2>&1 | Tee-Object reports/after_flake8.txt
python -m pylint after 2>&1 | Tee-Object reports/after_pylint.txt
python -m mypy after 2>&1 | Tee-Object reports/after_mypy.txt
python -m bandit -r after 2>&1 | Tee-Object reports/after_bandit.txt
python -m unittest discover -s tests -v 2>&1 |
    Tee-Object reports/unit_tests.txt
