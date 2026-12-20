@echo off
setlocal
echo === Lab 05 Static Analysis: AFTER code ===
python -m flake8 after
python -m pylint after
python -m mypy after
python -m bandit -r after
echo.
echo === Unit Tests ===
python -m unittest discover -s tests -v
pause
