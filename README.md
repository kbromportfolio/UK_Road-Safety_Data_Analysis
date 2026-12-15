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

- Created and activated a Python virtual environment.
- Installed the project dependencies from `requirements.txt`.
- Confirmed that the project structure is ready for Phase 1 data profiling.

## Phase 2: Data cleaning

- Reviewed the planned data-cleaning tasks and deliverables.
- Defined standardisation, invalid-record, duplicate, derived-field, and cleaned-data output requirements.
- Confirmed that cleaned datasets will be stored in `data/cleaned_data/`.
- Saved the cleaned 2025 collision dataset to `data/cleaned_data/dft-road-casualty-statistics-collision-2025-cleaned.csv`.
- Recreate it with `python notebooks\02_data_cleaning.py`.


## Phase 3: Exploratory and statistical analysis
- Reviewed the planned exploratory and statistical analysis tasks and deliverables.
- Created `notebooks/03_data_analysis.ipynb` for the 2025 collision dataset.
- Exported supporting Phase 3 tables and metrics to `reports/phase3_tables/`.

## Phase 4: Visualisation

- Created `notebooks/04_data_visualisation.ipynb` and its reusable plotting script.
- Exported temporal, category, severity-share, and LSOA concentration figures to `images/`.
- The figures are descriptive; they do not adjust for exposure or establish risk or causation.

Run the plotting script from the project root to regenerate the images:

```powershell
python notebooks\04_data_visualisation.py
```

## Phase 5: Reporting

- Summarised and cross-checked the 2025 findings against the source and validated aggregate tables.
- Documented data limitations, descriptive caveats, and prioritised evidence-based recommendations.
- Report: [findings_and_recommendations.md](reports/findings_and_recommendations.md)

## Milestone status

Phases 1 through 5 are complete: the dataset is cleaned and analysed, visualisations have been exported, and findings and recommendations are documented.

