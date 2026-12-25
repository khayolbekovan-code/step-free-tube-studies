"""Write the two small tables Power BI needs. Whole numbers only, so any regional setting reads them correctly."""
from common import *
yr=pd.read_csv(DATA/"footfall_by_year.csv").set_index("year")
rows=[(s,series,y,round(100*yr.loc[y,col]/yr.loc[2019,col])) for s in PICKS for series,col in(("This station",s),("All Tube stations","All Tube stations")) for y in yr.index]
pd.DataFrame(rows,columns=["station","series","year","index_2019_100"]).to_csv(DATA/"powerbi_figure2.csv",index=False)
o=short.reset_index()
pd.DataFrame({"station":o.station,"group":o.station.isin(PICKS).map({True:"Recommended",False:"Next best"}),"weekend_change_pct":((o.weekend_ratio-1)*100).round().astype(int)}).to_csv(DATA/"powerbi_figure3.csv",index=False)
