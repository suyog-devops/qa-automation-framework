# Setup Guide — QA Automation Framework (pytest)

This document records, in sequence, the steps followed to set up and build the automation framework using pytest.

## Step 1 — Create and activate a virtual environment (venv)

A virtual environment keeps this project's dependencies isolated from the system Python and other projects.

**Create the venv:**

```bash
python -m venv venv
```

**Activate it:**

- Windows (Git Bash):
  ```bash
  source venv/Scripts/activate
  ```
- Windows (PowerShell):
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
- Windows (cmd):
  ```cmd
  venv\Scripts\activate.bat
  ```
- macOS / Linux:
  ```bash
  source venv/bin/activate
  ```

Once activated, your shell prompt shows `(venv)`.

## Step 2 — Upgrade pip and install requirements

**Upgrade pip to the latest version:**

```bash
python -m pip install --upgrade pip
```

**Install the project dependencies from `requirements.txt`:**

```bash
pip install -r requirements.txt
```

The dependencies installed are:

| Package | Version | Purpose |
|---------|---------|---------|
| pytest | 8.3.4 | Test framework / runner |
| requests | 2.32.3 | HTTP client for API calls |
| python-dotenv | 1.0.1 | Load environment variables from `.env` |
| pyyaml | 6.0.2 | Parse YAML config / test data |
| pydantic | 2.10.4 | Data validation and models |
| tenacity | 9.0.0 | Retry logic for flaky operations |
| pytest-xdist | 3.6.1 | Parallel test execution |
| pytest-html | 4.1.1 | HTML test reports |

**Verify the install:**

```bash
pip list
pytest --version
```

---

_More steps to be added as the framework is built out._
