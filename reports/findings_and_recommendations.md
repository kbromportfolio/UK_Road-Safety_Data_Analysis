# Phase 5 Findings and Recommendations

## Scope and evidence base

This report summarises the 2025 Great Britain collision-level analysis using the supplied source file:

- `data/raw_data/dft-road-casualty-statistics-collision-2025.csv`
- `101,525` collision records
- `127,883` casualties
- `183,948` vehicles
- `44` source fields

The validated aggregate tables and visualisations used for this report are in `reports/phase3_tables/` and `images/`. The conclusions below are descriptive and were reviewed against those source aggregates and the raw file.

## Validated findings

### Overall collision severity

- The dataset contains `1,453` fatal, `25,191` serious, and `74,881` slight collisions.
- Fatal or serious collisions account for `26.24%` of all records (`26,644` of `101,525`).

### Temporal patterns

- November had the highest recorded monthly count (`9,188` collisions), followed by May (`8,849`) and July (`8,762`).
- February had the lowest monthly count (`7,155`), `1,033` fewer than November (`-11.2%` relative to November).
- Hour 17:00 had the highest hourly count (`8,877` collisions), followed by 16:00 (`8,678`) and 15:00 (`8,381`).
- Hour 04:00 had the lowest count (`634` collisions). Late-night hours 01:00-02:00 had the highest fatal-or-serious shares in the hourly table (approximately `32.3-32.8%`), although their counts are much lower than peak daytime hours.

### Road and location patterns

- Rural collisions had a higher fatal-or-serious share than urban collisions:
  - Urban: `67,148` collisions; `23.87%` fatal or serious.
  - Rural: `34,373` collisions; `30.88%` fatal or serious.
- Single carriageways accounted for `74,150` collisions, the largest road-type group. Their fatal-or-serious share was `27.93%`.
- Roundabouts had the lowest observed fatal-or-serious share among named road types (`19.47%`) and `6,795` collisions.
- The source also contains `1,953` road-type records coded as unknown (`9`); these were excluded from the named road-type summary.
- The local-authority numeric field (`local_authority_district`) contains `-1` for the analysed records, so the planned local-authority ranking produced no usable authorities. The alternative ONS district field should be tested in later work.

### Lighting, weather, and surface conditions

- Darkness without lighting had the highest fatal-or-serious share among named lighting categories: `36.29%` across `5,682` collisions.
- By comparison, daylight had a `25.33%` fatal-or-serious share across `72,814` collisions.
- Darkness with lights lit had a `26.82%` share across `20,705` collisions.
- Fine, high winds had a `32.17%` fatal-or-serious share across `715` collisions, and fog or mist had `32.16%` across `342` collisions.
- Fine weather with no high winds had the largest count (`83,405`) and a `26.78%` fatal-or-serious share.
- Flooded roads had the highest named surface-category share (`32.45%`) but only `151` collisions. Wet or damp roads had `22,312` collisions and a `27.44%` share.
- Snow and frost or ice groups are small compared with dry roads and should not be overstated.

### Geographic concentration

- Among England-only LSOA codes, `E01032739` had the highest count (`126` collisions), followed by `E01004736` (`99`) and `E01002444` (`74`).
- These are count concentrations, not evidence that the areas have the highest collision risk.
- The top locations should be interpreted alongside population, road length, traffic volume, and the geographic distribution of trips.

## Limitations and caveats

1. **No exposure denominator:** Collision counts do not account for traffic volume, vehicle-kilometres, road length, population, or trip frequency. Higher counts can reflect more activity rather than higher risk.
2. **Descriptive, not causal:** Category differences show associations within recorded 2025 collisions. They do not establish that weather, lighting, road type, or rural status caused more severe outcomes.
3. **Single year:** The source covers 2025 only, so trends, seasonality, anomalies, and intervention effects cannot be established over time.
4. **Missing or special codes:** Unknown, unallocated, invalid, or sentinel values (including `-1`, `9`, and unknown categories) may be incomplete or excluded. The local-authority district field is unusable for this source.
5. **Category sample sizes:** Some high shares are based on small groups, particularly flood, fog, snow, high winds, and late-night hours. They have wide uncertainty and can be unstable.
6. **Collision-level severity measure:** Severity is assigned to each collision. The result is not a casualty-level severity distribution, and collision severity may differ from the experience of individual casualties.
7. **Geographic coverage:** The LSOA review included only codes beginning with `E`. It was not a Great Britain-wide, mapped, or area-rate analysis.
8. **Aggregation effects:** The reported shares and totals combine heterogeneous locations and road environments. Confounding factors were not controlled.
9. **Data provenance and updates:** The analysis relies on the supplied 2025 release snapshot. Completeness and later corrections are unknown.
10. **Duplicate and date review:** The source has no duplicate `collision_index` values and no invalid collision dates or times in the supplied file. Data quality rules for invalid sentinel values remain category-specific.

## Prioritised recommendations

### Priority 1: Targeted follow-up where observed severity shares are highest

Use the findings to define local investigation areas, not automatic intervention areas:

- Review night-time safety in locations with unlit or poorly illuminated roads, especially alongside the observed `36.29%` fatal-or-serious share in darkness with no lighting.
- Examine rural road segments and single carriageways for engineering, speed, junction, and lighting risks.
- Investigate the evening peak at 16:00-18:00 for demand-management and road-safety treatments.
- Treat high-wind, fog, flood, wet-surface, and late-night findings as triggers for further review because of small denominators or confounding.

Evidence: source collision counts and shares in `light_summary.csv`, `urban_rural_summary.csv`, `road_type_summary.csv`, `hourly_collision_casualty_summary.csv`, and `road_surface_summary.csv`.

### Priority 2: Add exposure and denominator data

- Add traffic volume or vehicle-kilometres, road length, population, and trip counts.
- Calculate collision rates and fatal-or-serious rates per vehicle-kilometre or per comparable exposure unit.
- Rank locations and categories using both counts and exposure-adjusted rates.
- Add confidence intervals or uncertainty summaries to smaller groups.

This is the most important step before any conclusion that one place or condition is proportionately more dangerous.

### Priority 3: Complete geographic authority analysis

- Investigate `local_authority_ons_district` and `local_authority_highway` instead of the unusable numeric `local_authority_district` field.
- Add authority and LSOA names or a lookup, then rank authorities and locations using exposure-adjusted measures.
- Produce maps with consistent area boundaries and avoid direct comparisons between unequal area sizes.

### Priority 4: Model severity while controlling for confounders

- Use multivariable statistical models to examine how lighting, road type, speed, rurality, weather, and time relate to fatal-or-serious severity.
- Include missing-value and category sensitivity analyses.
- Report adjusted estimates and uncertainty, not only raw proportions.
- Obtain suitable crash, vehicle, casualty, and road-network data if available for stronger matching and interaction analysis.

### Priority 5: Extend the time series and evaluate interventions

- Repeat the analysis for multiple years.
- Compare 2025 with preceding and following periods.
- Define and evaluate road-safety interventions using appropriate baselines, treatment locations, and comparable controls.
- Track changes in both absolute counts and exposure-adjusted rates.

## Conclusion

The source records are internally complete for dates and times, unique by `collision_index`, and provide consistent headline totals. The strongest evidence-ready observations are the monthly and hourly peaks, the higher rural fatal-or-serious share, the high severity share for darkness without lighting, and the concentration of recorded collisions in a limited set of LSOAs and road types.

These results support further investigation and local prioritisation. They do not support ranking roads or places as inherently riskier or attributing severity differences to specific conditions without exposure adjustment, confounder control, and multiple-year evidence.
