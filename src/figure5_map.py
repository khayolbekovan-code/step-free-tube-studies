"""Figure 5: recommendation map."""
from common import *
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Ellipse, Rectangle
AR=1/cos(radians(51.53));kx=AR/111.32;ky=1/111.2
fig,ax=plt.subplots(figsize=PAGE,facecolor=SURF);ax.set_facecolor("#eceff1");fig.subplots_adjust(left=LEFT,right=RIGHT,top=.866,bottom=.122)
P=[tuple(map(float,p.split(","))) for p in open(DATA/"london_outline.csv").read().strip().split(";")]
i,j=P.index((.179,51.505)),P.index((.163,51.505));P=P[:i]+P[j+1:]          # leave out the narrow river inlet, which only adds clutter
ax.fill(*zip(*P),color="#fdfdfc",ec="#c9c8c0",lw=1,zorder=0)
X0,Y1,DX,DY=-.525,51.70,.01443,.00899                    # cells of about 1 km
SHADE="#f8cfa6"
for j,row in enumerate(open(DATA/"no_access_grid.txt").read().split()):
    for i,ch in enumerate(row):
        if ch=="." or ord(ch)-65<4: continue               # show cells with 3,200 or more residents without access
        lo,la=X0+(i+.5)*DX,Y1-(j+.5)*DY
        if ((((df.lon-lo)/kx)**2+((df.lat-la)/ky)**2)**.5).min()>2.5: continue
        ax.add_patch(Rectangle((X0+i*DX,Y1-(j+1)*DY),DX*1.005,DY*1.005,fc=SHADE,ec="none",zorder=1))
CC,PC="#77756e","#1f3a7a"                             # no red here: red means recommended
def ln(q,c): ax.plot(df.loc[q].lon,df.loc[q].lat,color=SURF,lw=4.6,zorder=2,solid_joinstyle="round");ax.plot(df.loc[q].lon,df.loc[q].lat,color=c,lw=2.4,zorder=2.1,solid_joinstyle="round")
for q in(CEN,EAL,HAI): ln(q,CC)
for q in(PIC,T4,UXB): ln(q,PC)
f=df[df.group=="free"];ax.scatter(f.lon,f.lat,s=50,color=BLUE,ec=SURF,lw=1,zorder=4)
r=df[df.group!="free"].drop(PICKS);ax.scatter(r.lon,r.lat,s=9,color=SURF,ec="#6d6c66",lw=.8,zorder=3)
WHY={"Bethnal Green":("Helps the most residents,\njust ahead of Leytonstone",(-.055,51.446)),"Leytonstone":("2.4 km from the nearest\nexisting step-free station",(.104,51.541)),
 "Notting Hill Gate":("Busiest of the three,\neven at weekends",(-.235,51.446))}
NAME={"Bethnal Green":(0,.0125,"center"),"Leytonstone":(-.0175,.001,"right"),"Notting Hill Gate":(0,.0125,"center")}
for i,s in enumerate(PICKS,1):
    q=df.loc[s];ax.add_patch(Ellipse((q.lon,q.lat),2*kx,2*ky,fc=(.89,.29,.28,.25),ec=RED,lw=2.8,zorder=5))
    why,(x,y)=WHY.get(s,("",(q.lon+.04,q.lat-.05)));side=s=="Leytonstone"
    ax.annotate(f"$\\bf{{{i}.\\ {s.replace(' ',chr(92)+' ')}}}$\n{why}\n{q.new_firm:,.0f} residents gain access,\n{q.new_firm_disabled:,.0f} of them disabled",(q.lon,q.lat),(x,y),fontsize=13,ha="left" if side else "center",multialignment="left",va="center",linespacing=1.4,zorder=8,
        bbox=dict(boxstyle="round,pad=.55",fc="white",ec=RED,lw=1.8),arrowprops=dict(arrowstyle="-",color=RED,lw=1.8,shrinkB=9))
    dx,dy,h=NAME.get(s,(0,.0125,"center"));ax.text(q.lon+dx,q.lat+dy,s,ha=h,va="center",fontsize=14.5,fontweight="bold",zorder=9,path_effects=halo(4))
    ax.scatter(q.lon,q.lat,s=270,color=RED,ec="white",lw=2,zorder=9);ax.annotate(str(i),(q.lon,q.lat),ha="center",va="center_baseline",color="white",fontweight="bold",fontsize=12.5,zorder=10)
ax.text(.099,51.652,"Central line",ha="left",va="center",fontsize=12.5,fontweight="bold",color="#5b5953",zorder=7,path_effects=halo())
ax.text(-.378,51.458,"Piccadilly line",ha="center",va="center",fontsize=12.5,fontweight="bold",color=PC,zorder=7,path_effects=halo())
for s,dx,dy,h in(("Epping",.008,0,"left"),("Cockfosters",-.008,.003,"right"),("Uxbridge",-.008,0,"right"),("West Ruislip",-.006,.007,"right"),("Ealing Broadway",-.006,.006,"right"),("Heathrow Terminal 5",.0,.008,"center"),("Stratford",.009,-.004,"left"),("King's Cross St Pancras",-.008,.006,"right")):
    ax.text(df.loc[s].lon+dx,df.loc[s].lat+dy,s,ha=h,va="center",fontsize=11,color=INK2,zorder=7,path_effects=halo())
ax.annotate("Gap area: many\nresidents have no\nstep-free station\nwithin 1 km",(-.105,51.628),(-.075,51.657),fontsize=11.5,va="center",color=INK,linespacing=1.3,zorder=8,bbox=dict(boxstyle="round,pad=.4",fc="white",ec="#d98b3f",lw=1.4),arrowprops=dict(arrowstyle="-",color="#d98b3f",lw=1.4))
ax.text(-.522,51.695,"Why these three",fontsize=15,fontweight="bold",va="top",zorder=9)
l1="They help the most residents who have no other\n    step-free station nearby, now or planned." if PICKS_ARE_TOP else "They are among the stations that help the most residents\n    with no other step-free station nearby."
l2="Each one helps a different area." if NO_OVERLAP else "Some of their areas overlap."
ax.text(-.522,51.684,f"1. {l1}\n2. {l2}\n3. TfL has announced no plans for any of them.",fontsize=12.5,va="top",linespacing=1.45,zorder=9)
h=[Line2D([],[],ls="",marker="o",ms=13,mfc=(.89,.29,.28,.25),mec=RED,mew=2.4),Line2D([],[],ls="",marker="o",ms=8,color=BLUE),Line2D([],[],ls="",marker="o",ms=4,mfc=SURF,mec="#6d6c66")]
lg=ax.legend(h,["Within 1 km of a\nrecommended station","Step-free station\non these two lines","Other station\non these two lines"],loc="lower left",bbox_to_anchor=(.698,.075),facecolor="none",edgecolor="none",framealpha=0,fontsize=12,labelspacing=.7);lg.set_zorder(9)
x0=.052;ax.plot([x0,x0+5*kx],[51.414]*2,color=INK,lw=2,zorder=9);ax.text(x0+2.5*kx,51.418,"5 km",ha="center",fontsize=11,zorder=9)
ax.annotate("N",(.243,51.694),(.243,51.676),ha="center",fontsize=12,arrowprops=dict(arrowstyle="->",color=INK))
ax.set_xlim(-.563,.29);ax.set_ylim(51.405,51.705);ax.set_aspect(AR);ax.set_xticks([]);ax.set_yticks([])
for sp in ax.spines.values(): sp.set_visible(False)
p=df.loc[PICKS]
header(fig,5,"Which three stations should TfL study next?",f"Study {', '.join(PICKS[:-1])} and {PICKS[-1]} next",f"Together, step-free access there would help {p.new_firm.sum():,.0f} residents, including {p.new_firm_disabled.sum():,.0f} disabled residents")
note(fig,"Gap areas are squares of about 1 km with at least 3,200 residents who have no step-free station within 1 km (straight line), shown near the two lines only. They show where access\nis missing, not the exact area each station would help. Step-free stations on other lines, such as Whitechapel near Bethnal Green, are counted but not drawn.\n"
 "Source: Census 2021 table TS038 (nomisweb.co.uk); TfL station data feed, 20 Oct 2026, and Unified API (api.tfl.gov.uk); National Rail station pages, Dec 2026; ONS boundary.\nContains National Statistics and OS data © Crown copyright. Disabled: under the Equality Act. Counting method: see Figure 4. Code and data: github.com/khayolbekovan-code/step-free-tube-studies")
save(fig,"figure5")
