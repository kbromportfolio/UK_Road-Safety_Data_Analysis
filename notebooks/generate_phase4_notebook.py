from pathlib import Path

import nbformat as nbf


output = Path(__file__).with_name("04_data_visualisation.ipynb")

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
        "# Phase 4: Data Visualisation\n\n"
        "The figures below summarise the 2025 Phase 3 tables. They show recorded "
        "counts and descriptive fatal-or-serious shares, not exposure-adjusted "
        "risk or causal effects. The geographic figure ranks LSOA codes because "
        "the available data does not include boundaries or coordinates."
    ),
    nbf.v4.new_code_cell(
        "%matplotlib inline\n"
        "from IPython.display import Image, display\n"
        "%run 04_data_visualisation.py"
    ),
    nbf.v4.new_markdown_cell("## Temporal patterns"),
    nbf.v4.new_code_cell(
        "display(Image(filename=str(figure_paths['temporal_patterns'])))"
    ),
    nbf.v4.new_markdown_cell("## Collision counts by category"),
    nbf.v4.new_code_cell(
        "display(Image(filename=str(figure_paths['collision_counts_by_category'])))"
    ),
    nbf.v4.new_markdown_cell("## Fatal-or-serious share by category"),
    nbf.v4.new_code_cell(
        "display(Image(filename=str(figure_paths['fatal_serious_share_by_category'])))"
    ),
    nbf.v4.new_markdown_cell("## Geographic concentration"),
    nbf.v4.new_code_cell(
        "display(Image(filename=str(figure_paths['geographic_concentration_lsoa'])))"
    ),
]

nbf.write(notebook, output)
print(output)
