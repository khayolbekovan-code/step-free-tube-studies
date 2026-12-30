"""Build the five figures and the five-page report.  Usage: uv run python build.py

All five figures are drawn in Python. If powerbi/figure2.png or powerbi/figure3.png
exists (a Power BI screenshot), it replaces the Python version of that figure.
"""
import subprocess, sys
from pathlib import Path
import pymupdf

ROOT=Path(__file__).resolve().parent
FIGS=ROOT/"figures"
for s in("make_powerbi_data","figure1_access","figures2_and_3","figure4_gain","figure5_map"):
    subprocess.run([sys.executable,str(ROOT/"src"/f"{s}.py")],check=True)
report=pymupdf.open(); W,H,M=842,595,0               # A4 landscape, each figure fills the page
for n in range(1,6):
    shot=ROOT/"powerbi"/f"figure{n}.png"
    if n in(2,3) and shot.exists():
        page=pymupdf.open("pdf",pymupdf.open(shot).convert_to_pdf()); page[0].get_pixmap(dpi=150).save(FIGS/f"figure{n}.png"); made="Power BI"
    else:
        page=pymupdf.open(FIGS/f"figure{n}.pdf"); made="Python"
    report.new_page(width=W,height=H).show_pdf_page(pymupdf.Rect(M,M,W-M,H-M),page,0)
    print(f"Figure {n}: {made}")
LINK="github.com/khayolbekovan-code/step-free-tube-studies"      # make the address on the last page clickable
for box in report[-1].search_for(LINK): report[-1].insert_link({"kind":pymupdf.LINK_URI,"from":box,"uri":"https://"+LINK})
report.save(ROOT/"report.pdf",garbage=4,deflate=True)
print("Built report.pdf: 5 figures, one per page")
