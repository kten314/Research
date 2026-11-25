"""Usage: py2nb.py SRC.py OUT.ipynb [FILE_TO_EMBED]. Convert a '# %%' percent-format script into a .ipynb (markdown cells: '# %% [markdown]')."""
import sys, re, nbformat
src = open(sys.argv[1]).read()
nb = nbformat.v4.new_notebook()
for chunk in re.split(r"^# %%", src, flags=re.M)[1:]:
    head, _, body = chunk.partition("\n")
    if "[markdown]" in head:
        nb.cells.append(nbformat.v4.new_markdown_cell("\n".join(l[2:] if l.startswith("# ") else l.lstrip("#") for l in body.strip().splitlines())))
    else:
        nb.cells.append(nbformat.v4.new_code_cell(body.strip("\n")))
if len(sys.argv) > 3:   # embed a file as BUNDLE_B64 in a collapsed cell after the settings cell
    import base64
    b64 = base64.b64encode(open(sys.argv[3], "rb").read()).decode()
    c = nbformat.v4.new_code_cell("#@title Code bundle (phase1_kaggle.zip, base64) - leave as is\nBUNDLE_B64 = '" + b64 + "'")
    c.metadata["cellView"] = "form"
    nb.cells.insert(2, c)
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbformat.write(nb, sys.argv[2]); print(f"{len(nb.cells)} cells -> {sys.argv[2]}")
