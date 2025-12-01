. .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
pytest -q
