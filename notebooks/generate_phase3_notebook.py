from pathlib import Path

import nbformat as nbf


output = Path(__file__).with_name("03_data_analysis.ipynb")

notebook = nbf.v4.new_notebook(
    metadata={
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3",
        },
        "language_info": {"name": "python", "version": "3"},
    }
)

notebook.cells = [
    nbf.v4.new_markdown_cell(
        "# Phase 3: Exploratory and Statistical Analysis\n\n"
        "This notebook analyses the 2025 collision dataset. Its outputs are "
        "descriptive: they do not establish causality, risk exposure, or "
        "disproportionality. Unknown, unallocated, and historic `-1` category "
        "values are excluded from the relevant categorical comparisons."
    ),
    nbf.v4.new_code_cell("%matplotlib inline\n%run 03_data_analysis.py"),
    nbf.v4.new_markdown_cell("## Summary metrics"),
    nbf.v4.new_code_cell("from IPython.display import JSON\nJSON(metrics)"),
    nbf.v4.new_markdown_cell("## Monthly and within-day patterns"),
    nbf.v4.new_code_cell(
        "display(monthly)\n"
        "ax = monthly.plot(\n"
        "    x='month_name', y='collisions', kind='bar', legend=False,\n"
        "    figsize=(10, 4), title='Collisions by month in 2025'\n"
        ")\n"
        "ax.set_xlabel('Month')\n"
        "ax.set_ylabel('Collisions')\n\n"
        "display(hourly)"
    ),
    nbf.v4.new_markdown_cell(
        "## Severity by road and environment categories"
    ),
    nbf.v4.new_code_cell(
        "display(road_type)\n"
        "display(weather)\n"
        "display(light)\n"
        "display(surface)"
    ),
    nbf.v4.new_markdown_cell(
        "## Urban/rural and road-layout patterns"
    ),
    nbf.v4.new_code_cell(
        "display(urban_summary)\n"
        "display(road_layout)"
    ),
    nbf.v4.new_markdown_cell(
        "## Geographic concentration\n\n"
        "These tables show where records are concentrated; without population or "
        "traffic exposure, they cannot establish that an area has a higher "
        "collision risk."
    ),
    nbf.v4.new_code_cell(
        "display(authority.head(20))\n"
        "display(lsoa.head(20))"
    ),
]

nbf.write(notebook, output)
print(output)
