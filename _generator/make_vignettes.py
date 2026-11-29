"""Per-dataset vignette: a Markdown page, a statistics figure and an executed notebook.

    python _generator/make_vignettes.py                  # all five datasets
    python _generator/make_vignettes.py 02-nikel-laterit
    python _generator/make_vignettes.py --no-notebook    # pages and figures only

Needs numpy, pandas, matplotlib (+ nbformat, nbconvert, ipykernel for notebooks); see requirements-preview.txt.
Output: docs/<dataset>.md, figures/stats-<dataset>.png, docs/notebooks/<dataset>.ipynb.
Run make_preview.py first (or together) so figures/preview-<dataset>.png exists.
"""
import sys
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_preview as mp  # noqa: E402

ROOT = mp.ROOT
REPO = "ghoziankarami/orebit-datasets"

BLURB = {
    "01-emas-epitermal": ("Low-sulphidation epithermal gold-silver vein (Pongkor / Cikotok style).",
                          "Steep tabular vein, dip 75 deg. Gold is very skewed (CV 1.66 in vein): most samples are barren, a few are rich."),
    "02-nikel-laterit": ("Nickel laterite over ultramafic rock (Sorowako / Halmahera style).",
                         "Sub-horizontal layers: overburden, limonite, saprolite, bedrock. Nickel peaks in saprolite and varies little (CV 0.29)."),
    "03-timah-placer": ("Alluvial tin in a buried palaeochannel (Bangka-Belitung style).",
                        "Cassiterite concentrates in a thin basal layer (kaksa). Grade is erratic (CV 1.42) and only a narrow channel is ore."),
    "04-emas-open-pit": ("Open-pit gold (fictional Gunung Kencana): drillholes, topography and block model.",
                         "Steep stockwork with two grade shoots. Blocks are 15 x 15 x 10 m; topography is a ridge-and-valley surface."),
    "05-nikel-laterit-open-pit": ("Open-pit nickel laterite (fictional Lamonto): drillholes, topography and block model.",
                                  "Layered laterite profile, vertical holes. Blocks are 25 x 25 x 2 m so thin horizons are resolved."),
}


def lith_table(t, grade):
    """Mean/median/max of `grade` per lithology (assay midpoint falls inside the litho interval)."""
    a = t["assay"].dropna(subset=[grade]).copy()
    a["MID"] = (a.FROM + a.TO) / 2
    m = a.merge(t["litho"], on="BHID", suffixes=("", "_l"))
    m = m[(m.MID >= m.FROM_l) & (m.MID < m.TO_l)]
    g = m.groupby("LITH")[grade]
    out = pd.DataFrame({"samples": g.size(), "mean": g.mean(), "median": g.median(), "max": g.max()})
    return out.sort_values("mean", ascending=False).round(3), m


def stats_figure(folder, out_dir=ROOT / "figures", root=ROOT):
    """Grade histogram (log x for gold/tin) and grade by lithology (box plot)."""
    cfg = mp.DATASETS[folder]
    g, unit, log = cfg["grade"], cfg["unit"], cfg["log"]
    t = mp.load(folder, root)
    tab, m = lith_table(t, g)
    v = m[g][m[g] > 0]
    fig, (a, b) = plt.subplots(1, 2, figsize=(12, 4.2), constrained_layout=True)
    bins = np.geomspace(v.min(), v.max(), 50) if log else 50
    a.hist(v, bins=bins, color=mp.NAVY)
    if log:
        a.set_xscale("log")
    a.set(xlabel=f"{g} ({unit})", ylabel="samples", title=f"{g} distribution (n={len(v):,})")
    order = list(tab.index)
    b.boxplot([m.loc[m.LITH == k, g] for k in order], tick_labels=order, showfliers=False)
    if log:
        b.set_yscale("log")
    b.set(ylabel=f"{g} ({unit})", title=f"{g} by lithology")
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"stats-{folder}.png"
    fig.savefig(path, dpi=110)
    plt.close(fig)
    return path


def md_table(df, index_name):
    cols = [index_name, *df.columns]
    rows = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for k, r in df.iterrows():
        rows.append("| " + " | ".join([f"`{k}`", *[f"{x:,}" if isinstance(x, (int, np.integer)) else f"{x:g}" for x in r]]) + " |")
    return "\n".join(rows)


def block_summary(t, grade, cutoff):
    b = t["block_model"]
    vol = b.DX * b.DY * b.DZ
    t_ = vol * b.DENSITY
    d = pd.DataFrame({"DOMAIN": b.DOMAIN, "blocks": 1, "Mt": t_ / 1e6, "gm": t_ * b[grade] / 1e6})
    s = d.groupby("DOMAIN").sum()
    s["mean grade"] = s.gm / s.Mt
    ore = b[b[grade] >= cutoff]
    o_t = (ore.DX * ore.DY * ore.DZ * ore.DENSITY).sum() / 1e6
    return s[["blocks", "Mt", "mean grade"]].round(3), len(ore), o_t, float(ore[grade].mean())


def page(folder, root=ROOT):
    cfg = mp.DATASETS[folder]
    g, unit = cfg["grade"], cfg["unit"]
    t = mp.load(folder, root)
    tab, _ = lith_table(t, g)
    tr = t["collar"]
    a = t["assay"][g].dropna()
    head, body = BLURB[folder]
    L = [f"# {folder}", "", head, "", body, "",
         f"![preview](../figures/preview-{folder}.png)", "",
         "Left: plan view (collars, hole traces, samples). Middle: vertical section through the best slab. "
         + ("Right: one block-model bench." if "block_model" in t else ""), "",
         "## At a glance", "",
         "| | |", "|---|---|",
         f"| Holes | {len(tr):,} ({tr.TD.sum():,.1f} m drilled) |",
         f"| Assay intervals | {len(t['assay']):,} ({len(a):,} with {g}) |",
         f"| {g} | mean {a.mean():.3g}, median {a.median():.3g}, max {a.max():.3g} {unit} |",
         f"| Lithology intervals | {len(t['litho']):,} |"]
    if "block_model" in t:
        L.append(f"| Block model | {len(t['block_model']):,} blocks |")
        L.append(f"| Topography | {len(t['surface_topo']):,} grid points (+ DXF) |")
    L += ["", f"## {g} by lithology", "", md_table(tab, "LITH"), "", f"![stats](../figures/stats-{folder}.png)", ""]
    if "block_model" in t:
        s, n, o_t, o_g = block_summary(t, g, cfg["cutoff"])
        L += [f"## Block model by domain", "", md_table(s, "DOMAIN"), "",
              f"Above a {cfg['cutoff']} {unit} cut-off: {n:,} blocks, {o_t:.1f} Mt at mean {o_g:.3g} {unit} "
              "(illustration only, not a resource estimate).", ""]
    L += ["## Open it", "",
          f"- Notebook with every step: [`notebooks/{folder}.ipynb`](notebooks/{folder}.ipynb) "
          f"([Colab](https://colab.research.google.com/github/{REPO}/blob/main/docs/notebooks/{folder}.ipynb))",
          f"- Interactive 3D: [`3d/{folder}.html`](3d/{folder}.html) (download, open in a browser)",
          f"- Column dictionary and model notes: [`../{folder}/README.md`](../{folder}/README.md)", ""]
    return "\n".join(L)


def notebook(folder):
    import nbformat as nbf
    cfg = mp.DATASETS[folder]
    g, unit = cfg["grade"], cfg["unit"]
    head, body = BLURB[folder]
    bm = "block_model" in cfg or folder.endswith("open-pit")
    md, code = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell
    c = [
        md(f"# {folder}\n\n{head}\n\n{body}\n\nSynthetic data, CC BY 4.0. Run in Colab or locally; the first cell fetches the repository if needed.\n\n"
           f"[Open in Colab](https://colab.research.google.com/github/{REPO}/blob/main/docs/notebooks/{folder}.ipynb)"),
        code('import os, subprocess, sys\n'
             'if not os.path.exists("_generator/make_vignettes.py"):\n'
             '    for up in ("..", "../.."):\n'
             '        if os.path.exists(f"{up}/_generator/make_vignettes.py"):\n'
             '            os.chdir(up); break\n'
             '    else:  # e.g. Google Colab\n'
             f'        subprocess.run(["git", "clone", "--depth", "1", "https://github.com/{REPO}.git"], check=True)\n'
             '        os.chdir("orebit-datasets")\n'
             '        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "matplotlib", "plotly"], check=True)\n'
             'sys.path.insert(0, "_generator")\n'
             'import pandas as pd\n'
             'import make_preview as mp, make_vignettes as mv\n'
             'from IPython.display import Image, display\n'
             'pd.set_option("display.width", 140)\n'
             f'd = "{folder}"\nt = mp.load(d)'),
        md("## 1. The tables\n\nLines starting with `#` in a CSV are metadata and are skipped (`comment=\"#\"`). "
           "Blank cells mean *missing*, never zero."),
        code('for name, df in t.items():\n    print(f"--- {name}.csv  ({len(df):,} rows)")\n    display(df.head(4))'),
        md("## 2. From intervals to 3D positions\n\nAssays carry only depths. The hole path is computed from the survey by "
           "minimum curvature (`desurvey()` in `_generator/common.py`); each interval midpoint gets X, Y, Z."),
        code(f'comp = mp.composites(t)\ndisplay(comp[["BHID", "FROM", "TO", "{g}", "X", "Y", "Z"]].dropna().head())'),
        md("## 3. Preview\n\nPlan view, a vertical section through the best slab" + (", and a block-model bench." if bm else ".")),
        code('display(Image(str(mp.draw_preview(d, out_dir="figures"))))'),
        md(f"## 4. {g} by lithology"),
        code(f'tab, _ = mv.lith_table(t, "{g}")\ndisplay(tab)\ndisplay(Image(str(mv.stats_figure(d))))'),
    ]
    if bm:
        c += [md("## 5. Block model\n\nTonnage uses `DX*DY*DZ*DENSITY`. The cut-off is for illustration, not a resource estimate."),
              code(f's, n, tonnes, grade = mv.block_summary(t, "{g}", {cfg["cutoff"]})\ndisplay(s)\n'
                   f'print(f"{{n:,}} blocks >= {cfg["cutoff"]} {unit}: {{tonnes:.1f}} Mt at {{grade:.3g}}")')]
    c += [md("## Interactive 3D\n\nDrillholes, assay samples" + (", topography and blocks above cut-off" if bm else "") +
             ". Click legend entries to toggle layers. A pre-built page is in `docs/3d/` (GitHub does not run this cell)."),
          code('mp.figure_3d(d).show()')]
    nb = nbf.v4.new_notebook(cells=c)
    nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
    return nb


def build_notebook(folder, root=ROOT):
    import nbformat as nbf
    from nbconvert.preprocessors import ExecutePreprocessor
    nb = notebook(folder)
    ExecutePreprocessor(timeout=600, kernel_name="python3").preprocess(nb, {"metadata": {"path": str(root)}})
    for cell in nb.cells:  # the plotly cell is large and GitHub cannot run it; the 3D HTML page covers it
        if cell.cell_type == "code" and "figure_3d" in cell.source:
            cell.outputs = []
    out = Path(root) / "docs" / "notebooks"
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{folder}.ipynb"
    nbf.write(nb, path)
    return path


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    for name in args or mp.DATASETS:
        print(stats_figure(name))
        p = ROOT / "docs" / f"{name}.md"
        p.write_text(page(name))
        print(p)
        if "--no-notebook" not in sys.argv:
            print(build_notebook(name))
