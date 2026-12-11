# UK Road Safety Data Analysis

## Virtual environment setup

Create the virtual environment:

```powershell
python -m venv .venv
```

Activate it in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the project dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

**Note:** Run these commands from the project root directory, where `requirements.txt` is located.

## Phase 1: Setup and data profiling

**What I have done**

- Created and activated a Python virtual environment.
- Installed the project dependencies from `requirements.txt`.
- Confirmed that the project structure is ready for Phase 1 data profiling.

## Phase 2: Data cleaning

**What I have done**

- Reviewed the planned data-cleaning tasks and deliverables.
- Defined standardisation, invalid-record, duplicate, derived-field, and cleaned-data output requirements.
- Confirmed that cleaned datasets will be stored in `data/cleaned_data/`.
