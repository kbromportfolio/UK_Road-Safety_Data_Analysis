# UK Road Safety Data Analysis - Project Timeline

## Phase 1: Setup and data profiling

**Tasks**

- Confirm available source files and formats.
- Inspect schemas, value ranges, and date coverage.
- Record initial missing-value and duplicate findings.
- Finalise the data dictionary.

**Outputs**

- `01_data_profiling.ipynb`
- Initial data dictionary
- Initial data quality report

## Phase 2: Data cleaning

**Tasks**

- Standardise column names and data types.
- Remove or correct invalid records according to documented rules.
- Resolve duplicate records.
- Create derived fields needed for analysis.
- Save cleaned datasets to `data/cleaned_data/`.

**Outputs**

- `02_data_cleaning.ipynb`
- Cleaned data
- Updated data quality report

**What I have done**

- Documented the data-cleaning workflow and required deliverables.
- Defined the column, data-type, invalid-record, duplicate, and derived-field checks.
- Confirmed the cleaned-dataset location as `data/cleaned_data/`.

## Phase 3: Exploratory and statistical analysis

**Tasks**

- Analyse monthly and within-day collision and casualty patterns for 2025.
- Compare collision severity and casualty outcomes across road, weather, light, and surface categories.
- Compare collision counts, casualty totals, and fatal-or-serious shares between urban and rural locations.
- Examine road-layout and geographic patterns, distinguishing descriptive concentrations from risk or disproportionality conclusions.
- Use summary statistics and categorical comparisons without interpreting associations as causal effects.

**Outputs**

- `03_data_analysis.ipynb`
- Supporting aggregate tables, summary metrics, and documented analysis findings

## Phase 4: Visualisation

**Tasks**

- Create consistent temporal, categorical, and geographic charts.
- Review charts for misleading scales or missing context.
- Export final images to `images/`.

**Outputs**

- `04_data_visualisation.ipynb`
- Final figures

## Phase 5: Reporting

**Tasks**

- Summarise validated findings.
- Document limitations and caveats.
- Provide prioritised, evidence-based recommendations.
- Review all conclusions against the source data.

**Outputs**

- `reports/findings_and_recommendations.md`

## Milestone status

Phases 1 through 5 are complete: the dataset is cleaned and analysed, visualisations have been exported, and findings and recommendations are documented. Phase dates should be updated once the delivery schedule is confirmed.

