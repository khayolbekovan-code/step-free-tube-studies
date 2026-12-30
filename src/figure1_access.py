"""Figure 1: which stations are step-free, station by station."""
from common import *
import matplotlib.pyplot as plt
n=df.group.value_counts()
fig,ax=plt.subplots(figsize=(14.5,10.6),facecolor=SURF);fig.subplots_adjust(left=.025,right=.985,top=.815,bottom=.08);ax.axis("off")
ax.set_xlim(0,4);ax.set_ylim(38.4,-1.8)
STY={"free":dict(marker="o",color=BLUE,markerfacecolor=BLUE),"partial":dict(marker="o",color=BLUE,markerfacecolor=SURF),"programme":dict(marker="o",color=AMBER,markerfacecolor=AMBER),"gap":dict(marker="s",color=RED,markerfacecolor=RED)}
NOTE={"D":"one direction only","O":"other lines only","W":"manual wheelchairs only"}
def strip(col,y0,seq,title):
    x=col+.045
    ax.text(col+.02,y0-1.2,title,fontsize=13,fontweight="bold",va="center");ax.plot([x,x],[y0,y0+len(seq)-1],color="#cfcec6",lw=4,zorder=1)
    for k,s in enumerate(seq):
        r=df.loc[s];g=r.group=="gap";pick=s in PICKS
        ax.plot(x,y0+k,ls="",ms=10.5,mew=2,zorder=3,**STY[r.group])
        t=ax.text(x+.05,y0+k,s,va="center",fontsize=11.3,color=INK if g else INK2,fontweight="bold" if g else "normal")
        if r.status in NOTE: ax.annotate(NOTE[r.status],xy=(1,.5),xycoords=t,xytext=(6,0),textcoords="offset points",va="center",fontsize=9.8,color=INK2,style="italic")
        if pick: ax.annotate("recommended",xy=(1,.5),xycoords=t,xytext=(9,0),textcoords="offset points",va="center",fontsize=10,color="white",fontweight="bold",bbox=dict(boxstyle="round,pad=.25",fc=RED,ec="none"))
strip(0,0,CEN,"Central: West Ruislip to Epping")
strip(1,0,HAI,"Central: Hainault loop");strip(1,len(HAI)+2.8,EAL,"Central: Ealing Broadway branch")
strip(2,0,PIC,"Piccadilly: Heathrow to Cockfosters")
strip(3,0,UXB,"Piccadilly: Uxbridge branch");strip(3,len(UXB)+2.8,T4,"Piccadilly: Terminal 4 loop")
header(fig,.03,.975,f"{n['gap']} of {len(df)} stations have no step-free access and no plans for it",
 "Covers the Central and Piccadilly lines only, not the whole Tube. Step-free means you can get from the street to the platform without using stairs or escalators.")
from matplotlib.lines import Line2D
k=[Line2D([],[],ls="",ms=11,mew=2,**STY[g]) for g in("gap","programme","partial","free")]
fig.legend(k,[f"No access, no plans ({n['gap']})",f"TfL is planning or building it ({n['programme']})",f"Only partly step-free ({n['partial']})",f"Step-free ({n['free']})"],loc="upper left",bbox_to_anchor=(.02,.905),ncol=4,frameon=False,fontsize=12.5,handletextpad=.3,columnspacing=2.2)
fig.text(.03,.018,"Stations on two branches are listed twice but counted once. “No plans” means no scheme announced by Dec 2026.\nA station counts as step-free only if lifts, ramps or level paths link the street to all its Central or Piccadilly platforms. Hounslow West is only partly step-free: its stairlift takes manual wheelchairs only.\nSource: TfL station data feed, 20 Oct 2026 (api.tfl.gov.uk), checked against TfL’s step-free Tube guide, Dec 2026; TfL and council announcements.",fontsize=11.5,color=INK2,linespacing=1.35)
save(fig,"figure1")
