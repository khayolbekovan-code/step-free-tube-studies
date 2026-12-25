"""Build the five-page report.  Usage: uv run python build.py

Figures 1, 4 and 5 are drawn here in Python. Figures 2 and 3 are made in Power BI.
Save them as powerbi/figure2.png and powerbi/figure3.png (screenshots are fine),
or as one two-page file, powerbi/powerbi_export.pdf.
"""
import subprocess, sys
from pathlib import Path
import pymupdf

ROOT=Path(__file__).resolve().parent
FIGS,PBI=ROOT/"figures",ROOT/"powerbi"
for s in("make_powerbi_data","figure1_access","figure4_gain","figure5_map"):
    subprocess.run([sys.executable,str(ROOT/"src"/f"{s}.py")],check=True)
print("Built Figures 1, 4 and 5")

def powerbi_page(n):
    """Return Figure n as a one-page PDF, from a screenshot or from the Power BI export."""
    png,export=PBI/f"figure{n}.png",PBI/"powerbi_export.pdf"
    if png.exists():
        return pymupdf.open("pdf",pymupdf.open(png).convert_to_pdf())
    if export.exists():
        d=pymupdf.open(export)
        if len(d)!=2: sys.exit(f"powerbi_export.pdf must have exactly 2 pages, but it has {len(d)}.")
        one=pymupdf.open(); one.insert_pdf(d,from_page=n-2,to_page=n-2); return one
    return None

two,three=powerbi_page(2),powerbi_page(3)
missing=[f"figure{n}.png" for n,p in((2,two),(3,three)) if p is None]
if missing: sys.exit("Report not built yet. Still needed in the powerbi folder: "+" and ".join(missing))
for n,p in((2,two),(3,three)): p[0].get_pixmap(dpi=150).save(FIGS/f"figure{n}.png")
report=pymupdf.open(); W,H,M=842,595,14              # A4 landscape, small margin
for p in(pymupdf.open(FIGS/"figure1.pdf"),two,three,pymupdf.open(FIGS/"figure4.pdf"),pymupdf.open(FIGS/"figure5.pdf")):
    report.new_page(width=W,height=H).show_pdf_page(pymupdf.Rect(M,M,W-M,H-M),p,0)
report.save(ROOT/"report.pdf",garbage=4,deflate=True)
print("Built report.pdf: 5 figures, one per page")
