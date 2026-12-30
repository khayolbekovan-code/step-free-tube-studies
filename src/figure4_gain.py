"""Figure 4: residents who gain access, disabled residents, and how busy each station is, on the same rows."""
from common import *
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
gap=df[df.group=="gap"];rest=[s for s in short.index if s not in PICKS][:5]
busy=list(gap.sort_values("annual_2025",ascending=False).index[:4]);assert (gap.new_firm[busy]==0).all()   # the note in the chart depends on this
blocks=[("Recommended",sorted(PICKS,key=lambda s:-df.new_firm[s])),("Next best",rest),("Busiest four,\nno access or\nplans",busy)]
fig,axs=plt.subplots(1,3,figsize=PAGE,sharey=True,facecolor=SURF,gridspec_kw=dict(width_ratios=[1.15,.8,1],wspace=.07));fig.subplots_adjust(left=.258,right=.965,top=.798,bottom=.208)
a,d,b=axs;y=0;ticks=[];names=[]
for t,ss in blocks:
    rec=t=="Recommended";c=RED if rec else "#bdbcb3";w="bold" if rec else "normal"
    a.text(-.755,y+(len(ss)-1)/2,t,transform=a.get_yaxis_transform(),fontsize=13.5,fontweight="bold",va="center",color="#b3282d" if rec else INK)
    if ss is busy:
        for ax,x1 in((a,1),(d,.97)): ax.add_patch(Rectangle((0,y-.45),x1,len(ss)-.1,transform=ax.get_yaxis_transform(),fc="#f1f0ea",ec="none",zorder=0,clip_on=False))
        a.text(.16,y+1.5,"0 = residents within 1 km have\nanother step-free station\nnearby, now or planned",transform=a.get_yaxis_transform(),fontsize=13,fontweight="bold",va="center",linespacing=1.35)
    for s in ss:
        r=df.loc[s]
        for ax,v,lab,pad in((a,r.new_firm/1e3,f"{r.new_firm:,.0f}",.4),(d,r.new_firm_disabled/1e3,f"{r.new_firm_disabled:,.0f}",.06),(b,r.annual_2025/1e6,f"{r.annual_2025/1e6:.1f}m",.9)):
            ax.barh(y,v,color=c,height=.68);ax.text(v+pad,y,lab,va="center",fontsize=12.5,fontweight=w)
        ticks.append(y);names.append(s);y+=1
    y+=.8
for ax,m,h in((a,32,"Residents who would gain a\nstep-free station within 1 km"),(d,4.9,"Of those,\ndisabled residents"),(b,64,"Passenger entries\nand exits in 2025")):
    ax.set_facecolor(SURF);ax.set_xlim(0,m);ax.set_xticks([]);ax.tick_params(length=0);ax.spines["bottom"].set_visible(False);ax.set_title(h,loc="left",fontsize=13.5,fontweight="bold",pad=10,linespacing=1.25)
a.set_ylim(y-1.2,-.6);a.set_yticks(ticks,names,fontsize=13)
for l in a.get_yticklabels(): l.set_fontweight("bold" if l.get_text() in PICKS else "normal")
p=df.loc[PICKS]
header(fig,4,"Which upgrades would reach people with no other option nearby?","These three would help the most residents who lack step-free access nearby" if PICKS_ARE_TOP else "What each study would add",
 f"Together {p.new_firm.sum():,.0f} residents, including {p.new_firm_disabled.sum():,.0f} disabled residents. By this measure, the four busiest stations with no access or plans add no residents.")
rob=" Using 1.2 km gives the same top three; at 800 m, Mile End replaces Leytonstone.\nOne census area (4,279 residents) lies almost exactly 1 km from Bethnal Green. Without it, Bethnal Green would help 21,925 and still be in the top three." if set(PICKS)=={"Bethnal Green","Leytonstone","Notting Hill Gate"} else ""
note(fig,"How it is counted: residents of census areas (LSOAs) whose centre is within 1 km of the station in a straight line, and more than 1 km from any other step-free station, now or planned.\n"
 "These are estimates: a whole area is counted in or out by its centre, so they do not show exactly where people live within the 1 km.\n"
 "Only local residents are counted. Passengers who change trains at these four busy stations, or travel to them, could still benefit from step-free access there.\n"
 "The recommended stations are at least 6 km apart, so no resident is counted twice."+rob+"\n"
 f"“Next best”: the next five of {len(gap)} stations with no access and no plans, by residents. Disabled: under the Equality Act.\n"
 "Source: Census 2021 table TS038 (nomisweb.co.uk); TfL station data feed, 20 Oct 2026 (api.tfl.gov.uk); TfL Annual Station Counts 2025 (crowding.data.tfl.gov.uk);\n"
 "National Rail station pages (nationalrail.co.uk). Websites accessed 24 and 25 Dec 2026. Census day was 21 March 2021.")
save(fig,"figure4")
