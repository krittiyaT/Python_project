# **Command Lind**\

```bash
# Create the environment once, then activate it when starting a new terminal.
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/data_extract.py
dbt run --select stg_suppliers --profiles-dir .
```
