"""Build the Kaggle notebook from bend_notebook.py and append DESIGN.md as an appendix."""
import json, os, subprocess, sys
import jupytext, nbformat

here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
nb = jupytext.read(os.path.join(here, "bend_notebook.py"))
design = open(os.path.join(root, "DESIGN.md")).read().replace("# Design and pre-registration", "## Appendix: design and pre-registration, as committed", 1)
log = subprocess.run(["git", "-C", root, "log", "--reverse", "--date=iso-strict", "--format=- `%h` %ad %s", "--", "DESIGN.md"], capture_output=True, text=True).stdout
nb.cells.append(nbformat.v4.new_markdown_cell(design.replace("\n## ", "\n### ") + "\n\n### Commits that touched the design file\n\n" + log))
nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
out = os.path.join(here, "kaggle"); os.makedirs(out, exist_ok=True)
nbformat.write(nb, os.path.join(out, "the-bend-mirage.ipynb"))
meta = dict(id="haileycheng/the-bend-mirage-code-and-appendix", title="The Bend Mirage: code and appendix", code_file="the-bend-mirage.ipynb", language="python",
            kernel_type="notebook", is_private="false", enable_gpu="false", enable_internet="false", dataset_sources=[], competition_sources=["nfl-big-data-bowl-2027"], kernel_sources=[])
json.dump(meta, open(os.path.join(out, "kernel-metadata.json"), "w"), indent=1)
print("cells:", len(nb.cells))
