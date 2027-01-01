# Workflows

| Workflow | Runs on | What it does |
| --- | --- | --- |
| [`checks.yml`](checks.yml) | Push to `main`, every pull request, by hand | Checks every STEP and STL file with [`tools/check.py`](../../tools/check.py) and lints the markdown |
