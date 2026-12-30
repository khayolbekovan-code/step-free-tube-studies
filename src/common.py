"""Shared data loading, rules and styling for the three Python figures."""
from itertools import combinations
from math import cos, hypot, radians
from pathlib import Path

import matplotlib as mpl
mpl.use("Agg")
import pandas as pd

ROOT=Path(__file__).resolve().parent.parent
DATA,FIGS,POWERBI=ROOT/"data",ROOT/"figures",ROOT/"powerbi"
from matplotlib import font_manager
_have={f.name for f in font_manager.fontManager.ttflist}
FONT=next(f for f in("Arial","Liberation Sans","Helvetica","DejaVu Sans") if f in _have)
mpl.rcParams.update({"font.family":FONT,"mathtext.fontset":"custom","mathtext.bf":FONT+":bold","font.size":11,"pdf.fonttype":42,"axes.spines.top":False,"axes.spines.right":False,
    "axes.edgecolor":"#c3c2b7","text.color":"#0b0b0b","axes.labelcolor":"#52514e","xtick.color":"#52514e","ytick.color":"#0b0b0b"})
INK,INK2,GREY="#0b0b0b","#52514e","#b9b8b0"
BLUE,AMBER,RED="#2a78d6","#eda100","#e34948"
SURF="#fcfcfb"
PICKS=["Bethnal Green","Leytonstone","Notting Hill Gate"]      # <- change your three stations here
# Stations where TfL has a study, design or build announced (press releases, 2024 to Dec 2026)
PROGRAMME={"Leyton","Alperton","Arnos Grove","Eastcote","White City","North Acton","Hatton Cross","Ruislip","Snaresbrook",
    "South Harrow","Wood Green","Barkingside","Turnham Green","Rayners Lane","South Kensington"}
df=pd.read_csv(DATA/"stations.csv").set_index("station")
def group(r):
    if r.status=="F": return "free"
    if r.name in PROGRAMME: return "programme"
    return "partial" if r.status in("D","O","W") else "gap"
df["group"]=df.apply(group,axis=1)
df["change"]=df.annual_2025/df.annual_2019-1
df["weekday"]=(df.mon+3*df.midweek+df.fri)/5
df["weekend"]=(df.sat+df.sun)/2
df["weekend_ratio"]=df.weekend/df.weekday
short=df[df.group=="gap"].sort_values("new_firm",ascending=False).head(8)
unknown=[p for p in PICKS if p not in short.index]
if unknown: raise SystemExit(f"Not among the 8 leading stations: {unknown}")
def km(a,b):
    p,q=df.loc[a],df.loc[b]
    return hypot((p.lon-q.lon)*111.32*cos(radians(51.53)),(p.lat-q.lat)*111.2)
PICKS_ARE_TOP=set(PICKS)==set(short.index[:len(PICKS)])          # the headline claim depends on this
NO_OVERLAP=all(km(a,b)>2 for a,b in combinations(PICKS,2))       # 1 km circles cannot meet
def save(fig,name):
    FIGS.mkdir(exist_ok=True)
    for ext in("png","pdf"): fig.savefig(FIGS/f"{name}.{ext}",dpi=200,facecolor=SURF)
CORE=["White City","Shepherd's Bush","Holland Park","Notting Hill Gate","Queensway","Lancaster Gate","Marble Arch","Bond Street","Oxford Circus","Tottenham Court Road","Holborn","Chancery Lane","St Paul's","Bank","Liverpool Street","Bethnal Green","Mile End","Stratford","Leyton","Leytonstone"]
CEN=["West Ruislip","Ruislip Gardens","South Ruislip","Northolt","Greenford","Perivale","Hanger Lane","North Acton","East Acton"]+CORE+["Snaresbrook","South Woodford","Woodford","Buckhurst Hill","Loughton","Debden","Theydon Bois","Epping"]
EAL=["Ealing Broadway","West Acton","North Acton"]
HAI=["Leytonstone","Wanstead","Redbridge","Gants Hill","Newbury Park","Barkingside","Fairlop","Hainault","Grange Hill","Chigwell","Roding Valley","Woodford"]
PIC=["Heathrow Terminal 5","Heathrow Terminals 2 & 3","Hatton Cross","Hounslow West","Hounslow Central","Hounslow East","Osterley","Boston Manor","Northfields","South Ealing","Acton Town","Turnham Green","Hammersmith","Barons Court","Earl's Court","Gloucester Road","South Kensington","Knightsbridge","Hyde Park Corner","Green Park","Piccadilly Circus","Leicester Square","Covent Garden","Holborn","Russell Square","King's Cross St Pancras","Caledonian Road","Holloway Road","Arsenal","Finsbury Park","Manor House","Turnpike Lane","Wood Green","Bounds Green","Arnos Grove","Southgate","Oakwood","Cockfosters"]
T4=["Heathrow Terminals 2 & 3","Heathrow Terminal 4","Hatton Cross"]
UXB=["Uxbridge","Hillingdon","Ickenham","Ruislip","Ruislip Manor","Eastcote","Rayners Lane","South Harrow","Sudbury Hill","Sudbury Town","Alperton","Park Royal","North Ealing","Ealing Common","Acton Town"]
assert set(CEN+EAL+HAI+PIC+T4+UXB)==set(df.index), set(df.index)^set(CEN+EAL+HAI+PIC+T4+UXB)
PAGE=(15,10.6)                                                    # A4 landscape shape, the same for every figure
LEFT,RIGHT=.035,.965
def header(fig,n,question,title,sub):
    """Question, headline and explanation, in the same place on every page."""
    fig.text(LEFT,.968,f"Question {n}: {question}",fontsize=13,fontweight="bold",color="#b3282d",va="top")
    fig.text(RIGHT,.968,f"Figure {n} of 5",fontsize=12,color=INK2,va="top",ha="right")
    fig.text(LEFT,.939,title,fontsize=23,fontweight="bold",va="top")
    fig.text(LEFT,.895,sub,fontsize=13,color=INK2,va="top",linespacing=1.35)
def note(fig,text):
    """Method and source note under a thin line, in the same place on every page."""
    from matplotlib.lines import Line2D
    top=.024+(text.count("\n")+1)*11*1.36/72/PAGE[1]+.012
    fig.add_artist(Line2D([LEFT,RIGHT],[top,top],color="#cfcec6",lw=1))
    fig.text(LEFT,.024,text,fontsize=11,color=INK2,linespacing=1.36,va="bottom")
def halo(w=3): 
    import matplotlib.patheffects as pe
    return [pe.withStroke(linewidth=w,foreground=SURF)]
