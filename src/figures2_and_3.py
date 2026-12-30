"""Figure 2: footfall since 2017. Figure 3: weekend use compared with weekdays."""
from common import *
import matplotlib.pyplot as plt
t=pd.read_csv(DATA/"powerbi_figure2.csv");w=pd.read_csv(DATA/"powerbi_figure3.csv").sort_values("weekend_change_pct")
fig,axs=plt.subplots(1,3,figsize=(14,7),sharey=True,facecolor=SURF);fig.subplots_adjust(left=.062,right=.975,top=.75,bottom=.19,wspace=.08)
for ax,(s,g) in zip(axs,t.groupby("station",sort=False)):
    ax.set_facecolor(SURF)
    for k,c,z in(("All Tube stations","#b9b8b0",1),("This station",RED,2)):
        q=g[g.series==k];v=q.index_2019_100.iloc[-1];o=g[g.series!=k].index_2019_100.iloc[-1];ax.plot(q.year,q.index_2019_100,color=c,lw=3,zorder=z)
        ax.text(2025.2,v+(3 if v>o else -3)*(abs(v-o)<8),v,va="center",fontsize=13,color="#b3282d" if z==2 else INK2,fontweight="bold" if z==2 else "normal")
    ax.set_title(s,loc="left",fontsize=15,fontweight="bold");ax.yaxis.grid(True,color="#ebeae4");ax.set_ylim(0,115);ax.set_xlim(2016.8,2026.6);ax.spines["left"].set_visible(False);ax.tick_params(length=0,labelsize=11.5);ax.tick_params(axis="x",pad=12);ax.set_xticks([2017,2019,2021,2023,2025])
header(fig,.03,.97,"Only Notting Hill Gate has recovered as well as the Tube overall","Yearly entries and exits, with 2019 set to 100. Red: this station. Grey: all Tube stations.\nBethnal Green and Leytonstone are chosen for the residents they would help, not for growth.",size=20,gap=.058)
fig.text(.03,.02,"How it is calculated: entries and exits in each year, divided by those in 2019, times 100. “All Tube stations” is the total for 264 stations counted every year.\nSource: TfL Annual Station Counts, 2017 to 2025 (crowding.data.tfl.gov.uk).\nTfL changed its counting method in 2024. Most of the fall came before that, but compare 2024 and 2025 with earlier years with care.",fontsize=11,color=INK2,linespacing=1.35)
axs[0].set_ylabel("Index (2019 = 100)",fontsize=12)
save(fig,"figure2")
fig,ax=plt.subplots(figsize=(14,7),facecolor=SURF);ax.set_facecolor(SURF);fig.subplots_adjust(left=.15,right=.96,top=.775,bottom=.155)
v=w.weekend_change_pct;ax.barh(w.station,v,height=.66,color=[RED if g=="Recommended" else "#bdbcb3" for g in w.group])
for i,(x,g) in enumerate(zip(v,w.group)): ax.text(x+(.6 if x>0 else -.6),i,f"{x:+d}%".replace("-","−"),va="center",ha="left" if x>0 else "right",fontsize=13,fontweight="bold" if g=="Recommended" else "normal")
ax.axvline(0,color=INK,lw=1);ax.set_xlim(-46,18);ax.set_xticks([]);ax.spines["bottom"].set_visible(False);ax.spines["left"].set_visible(False);ax.tick_params(length=0,labelsize=13)
for l in ax.get_yticklabels(): l.set_fontweight("bold" if l.get_text() in PICKS else "normal")
top=len(w)-.25;ax.text(-.8,top,"Quieter at weekends",ha="right",color=INK2,fontsize=12);ax.text(.8,top,"Busier at weekends",color=INK2,fontsize=12);ax.set_ylim(-.6,len(w)+.2)
header(fig,.03,.97,"Notting Hill Gate and Bethnal Green hold up best at weekends","How an average weekend day compares with an average weekday in 2025. Red: recommended. Grey: next five by residents helped.\nWhy it matters: where weekends stay busy, step-free access would be well used all week, not only for commuting.",size=20,gap=.058)
pc=lambda s,c: f"{100*(df.loc[s,c]/df.weekday[s]-1):+.0f}%".replace("-","−")
n,g="Notting Hill Gate","Bethnal Green"
fig.text(.03,.02,f"Saturdays and Sundays differ. {n}: Saturday {pc(n,'sat')}, Sunday {pc(n,'sun')}. {g}: Saturday {pc(g,'sat')}, Sunday {pc(g,'sun')}.\n"
 "How it is calculated: average of Saturday and Sunday entries and exits, compared with the average of Monday to Friday, using TfL’s “typical” count for each day.\n"
 "Source: TfL Annual Station Counts 2025, version 8.2 (crowding.data.tfl.gov.uk).",fontsize=11,color=INK2,linespacing=1.35)
save(fig,"figure3")
