"""Draw what Figures 2 and 3 should look like. Guides only: the submitted versions are made in Power BI."""
from common import *
import matplotlib.pyplot as plt
t=pd.read_csv(DATA/"powerbi_figure2.csv");w=pd.read_csv(DATA/"powerbi_figure3.csv").sort_values("weekend_change_pct")
tag=lambda f: f.text(.98,.02,"TARGET FOR POWER BI, NOT FOR SUBMISSION",ha="right",va="bottom",fontsize=9,color="#a9a89f")
fig,axs=plt.subplots(1,3,figsize=(14,7),sharey=True,facecolor=SURF);fig.subplots_adjust(left=.045,right=.975,top=.75,bottom=.14,wspace=.08)
for ax,(s,g) in zip(axs,t.groupby("station",sort=False)):
    ax.set_facecolor(SURF)
    for k,c,z in(("All Tube stations","#b9b8b0",1),("This station",RED,2)):
        q=g[g.series==k];v=q.index_2019_100.iloc[-1];o=g[g.series!=k].index_2019_100.iloc[-1];ax.plot(q.year,q.index_2019_100,color=c,lw=3,zorder=z)
        ax.text(2025.2,v+(3 if v>o else -3)*(abs(v-o)<8),v,va="center",fontsize=13,color="#b3282d" if z==2 else INK2,fontweight="bold" if z==2 else "normal")
    ax.set_title(s,loc="left",fontsize=15,fontweight="bold");ax.yaxis.grid(True,color="#ebeae4");ax.set_ylim(0,115);ax.set_xlim(2016.8,2026.6);ax.spines["left"].set_visible(False);ax.tick_params(length=0,labelsize=11.5);ax.set_xticks([2017,2019,2021,2023,2025])
header(fig,.03,.97,"Only Notting Hill Gate has recovered as well as the Tube overall","Entries and exits, with 2019 set to 100. Red: this station. Grey: all Tube stations.\nBethnal Green and Leytonstone are chosen for the residents they would help, not for growth.",size=20,gap=.058)
fig.text(.03,.02,"Source: TfL Annual Station Counts, 2017 to 2025. TfL changed its counting method in 2024, after most of the fall.",fontsize=11.5,color=INK2);tag(fig)
fig.savefig(POWERBI/"target_figure2.png",dpi=130,facecolor=SURF)
fig,ax=plt.subplots(figsize=(14,7),facecolor=SURF);ax.set_facecolor(SURF);fig.subplots_adjust(left=.15,right=.96,top=.8,bottom=.1)
v=w.weekend_change_pct;ax.barh(w.station,v,height=.66,color=[RED if g=="Recommended" else "#bdbcb3" for g in w.group])
for i,(x,g) in enumerate(zip(v,w.group)): ax.text(x+(.6 if x>0 else -.6),i,f"{x:+d}%".replace("-","−"),va="center",ha="left" if x>0 else "right",fontsize=13,fontweight="bold" if g=="Recommended" else "normal")
ax.axvline(0,color=INK,lw=1);ax.set_xlim(-46,18);ax.set_xticks([]);ax.spines["bottom"].set_visible(False);ax.spines["left"].set_visible(False);ax.tick_params(length=0,labelsize=13)
for l in ax.get_yticklabels(): l.set_fontweight("bold" if l.get_text() in PICKS else "normal")
top=len(w)-.25;ax.text(-.8,top,"Quieter at weekends",ha="right",color=INK2,fontsize=12);ax.text(.8,top,"Busier at weekends",color=INK2,fontsize=12);ax.set_ylim(-.6,len(w)+.2)
header(fig,.03,.97,"Notting Hill Gate and Bethnal Green are busy all week","How an average weekend day compares with an average weekday in 2025. Red: recommended. Grey: next best.",size=20,gap=.058)
fig.text(.03,.02,"Source: TfL Annual Station Counts 2025.",fontsize=11.5,color=INK2);tag(fig)
fig.savefig(POWERBI/"target_figure3.png",dpi=130,facecolor=SURF)
