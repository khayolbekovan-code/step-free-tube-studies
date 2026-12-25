"""Figure 4: people who gain access next to how busy each station is, on the same rows."""
from common import *
import matplotlib.pyplot as plt
gap=df[df.group=="gap"];rest=[s for s in short.index if s not in PICKS][:5]
busy=list(gap.sort_values("annual_2025",ascending=False).index[:4]);assert (gap.new_firm[busy]==0).all()   # the title depends on this
blocks=[("Recommended",sorted(PICKS,key=lambda s:-df.new_firm[s])),("Next best",rest),("Busiest four",busy)]
fig,(a,b)=plt.subplots(1,2,figsize=(14,9.4),sharey=True,facecolor=SURF,gridspec_kw=dict(width_ratios=[1.15,1],wspace=.06));fig.subplots_adjust(left=.285,right=.965,top=.79,bottom=.11)
y=0;ticks=[];names=[]
for t,ss in blocks:
    fig_y=y+(len(ss)-1)/2
    a.text(-.645,fig_y,t,transform=a.get_yaxis_transform(),fontsize=13,fontweight="bold",va="center",ha="left",color="#b3282d" if t=="Recommended" else INK,linespacing=1.2)
    for s in ss:
        r=df.loc[s];c=RED if t=="Recommended" else "#bdbcb3";w="bold" if t=="Recommended" else "normal"
        a.barh(y,r.new_firm/1e3,color=c,height=.68);b.barh(y,r.annual_2025/1e6,color=c,height=.68)
        a.text(r.new_firm/1e3+.4,y,f"{round(r.new_firm,-2):,.0f}" if r.new_firm else "0: everyone nearby already has one",va="center",fontsize=12,fontweight=w)
        b.text(r.annual_2025/1e6+.8,y,f"{r.annual_2025/1e6:.1f}m",va="center",fontsize=12,fontweight=w)
        ticks.append(y);names.append(s);y+=1
    y+=.8
for ax,m,h in((a,31,"People who would gain a\nstep-free station within 1 km"),(b,60,"Entries and exits\nin 2025")):
    ax.set_facecolor(SURF);ax.set_xlim(0,m);ax.set_xticks([]);ax.tick_params(length=0);ax.spines["bottom"].set_visible(False);ax.set_title(h,loc="left",fontsize=13.5,fontweight="bold",pad=10,linespacing=1.25)
a.set_ylim(y-1.2,-.6);a.set_yticks(ticks,names,fontsize=12.5)
for l in a.get_yticklabels(): l.set_fontweight("bold" if l.get_text() in PICKS else "normal")
p=df.loc[PICKS]
header(fig,.03,.975,"The three recommended stations would help the most people" if PICKS_ARE_TOP else "What each study would add",
 f"Together about {p.new_firm.sum()/1e3:.0f},000 people, including {round(p.new_firm_disabled.sum(),-2):,.0f} disabled people. The four busiest would help nobody new.",size=21,gap=.042)
rob=" Using 1.2 km gives the same top three; at 800 m, Mile End replaces Leytonstone." if set(PICKS)=={"Bethnal Green","Leytonstone","Notting Hill Gate"} else ""
fig.text(.03,.02,"Counts residents with no other step-free station within 1 km (straight line), now or in announced plans."+rob+"\n"
 "Shows 12 of the 46 stations with no access and no plans. Disabled: under the Equality Act.\n"
 "Source: Census 2021 (ONS, Nomis); TfL station data feed, 20 Oct 2026; National Rail station pages, Dec 2026; TfL Annual Station Counts 2025.",fontsize=9.5,color=INK2,linespacing=1.35)
save(fig,"figure4")
