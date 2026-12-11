# UK Road Safety Data Analysis - Project Proposal

## 1. Project overview

This project analyses Department for Transport road collision data for Great Britain to describe patterns in collision severity, frequency, location, vehicle involvement, casualties, road conditions, weather, and time of day.

The project uses notebooks to profile, clean, analyse, and visualise the data, and concludes with evidence-based findings and recommendations for further investigation.

## 2. Objectives

- Assess data quality and document cleaning decisions.
- Explore collision patterns across time, location, road type, weather, and light conditions.
- Compare casualty and severity outcomes across collision contexts.
- Identify descriptive patterns in collision frequency and severity that merit further investigation.
- Produce clear visual summaries and evidence-based recommendations.

## 3. Research questions

1. Within 2025, how did monthly collision volume and severity vary?
2. When and where were collisions recorded most frequently?
3. Which recorded road, weather, light, and surface categories had higher fatal-or-serious shares?
4. How did vehicle and casualty totals vary between urban and rural collisions?
5. Which road layouts had the highest collision count and fatal-or-serious share, and can these data establish geographic or exposure-adjusted disproportionality?

## 4. Scope

### In scope

- Data profiling and validation.
- Cleaning and standardising source fields.
- Descriptive and exploratory analysis.
- Geographic mapping, temporal, and categorical visualisations.
- A summary of findings and recommendations.

### Out of scope

- Causal conclusions.
- Real-time traffic monitoring.
- Individual-driver identification or personally identifiable analysis.
- Operational deployment or policy implementation.

## 5. Data

The project uses the Department for Transport's 2025 collision-level file, `data/raw/dft-road-casualty-statistics-collision-2025.csv`, which contains 101,525 records and 44 source fields for Great Britain. The file includes date and time, location, collision severity, vehicle and casualty counts, road conditions, weather, and light conditions. It is not a linked vehicle- or casualty-level dataset, and it covers one calendar year. The cleaned output is stored under `data/cleaned/`.

The source fields are documented in `documents/data_dictionary.md`, and data quality checks and limitations are recorded in `documents/data_quality_report.md`.

## 6. Methodology

1. Profile source files and confirm schemas and coverage.
2. Standardise column names and data types.
3. Handle missing, invalid, and duplicate records using transparent rules.
4. Engineer analysis fields where appropriate.
5. Conduct descriptive exploratory, temporal, mapped geographic, and categorical analysis.
6. Build concise visualisations.
7. Translate observations into cautious findings and recommendations.

## 7. Deliverables

- Data profiling notebook.
- Data cleaning notebook.
- Exploratory analysis notebook.
- Visualisation notebook.
- Data dictionary.
- Data quality report.
- Project timeline.
- Findings and recommendations report.

## 8. Success criteria

- The source and cleaned datasets have documented schemas.
- Cleaning steps are reproducible and preserve source traceability.
- Key findings are supported by consistent aggregates and visualisations.
- Recommendations clearly distinguish observed patterns from unproven causal effects.
- Outputs are understandable to a non-specialist audience.

