# How to make Figures 2 and 3 in Power BI

These steps use Power BI in the browser, so they work on a Mac. This step is optional: `figures/figure2.png` and `figures/figure3.png` are Python versions, and they show what to aim for. If you save Power BI versions in this folder, the report uses those instead.

Button names can differ slightly between versions of Power BI.

## Figure 2: footfall since 2017

1. Go to app.powerbi.com and sign in with your university account.
2. Click **New report** (or **Create**), then **Paste or manually enter data**.
3. Open `data/powerbi_figure2.csv` in Numbers or Excel. Select everything, copy it, and paste it into the grid.
4. Turn on **Use first row as headers**.
5. Create a **blank** report, not the automatic one.
6. Add a **Line chart** and drag in these fields:
   - X-axis: `year` (choose **Don't summarize** if it shows a total)
   - Y-axis: `index_2019_100`
   - Legend: `series`
   - Small multiples: `station`
7. In the format settings:
   - Small multiples layout: 1 row, 3 columns
   - Y-axis range: 0 to 115
   - Line colours: `This station` #E34948, `All Tube stations` #B9B8B0
   - Legend: off
8. Add this text:
   - **Title:** Only Notting Hill Gate has recovered as well as the Tube overall
   - **Subtitle:** Entries and exits, with 2019 set to 100. Red: this station. Grey: all Tube stations. Bethnal Green and Leytonstone are chosen for the residents they would help, not for growth.
   - **Text box at the bottom:** the two lines at the bottom of `figures/figure2.png`
9. Save the report. Take a screenshot of the whole figure (Cmd + Shift + 4) and save it in this folder as `figure2.png`.

## Figure 3: weekends and weekdays

1. Make a second new report the same way, using `data/powerbi_figure3.csv`.
2. Add a **Stacked bar chart** and drag in these fields:
   - Y-axis: `station`
   - X-axis: `weekend_change_pct`
   - Legend: `group`
3. Sort by `weekend_change_pct`, descending.
4. In the format settings:
   - Bar colours: Recommended #E34948, Next best #BDBCB3
   - Data labels: on
   - X-axis, gridlines and legend: off
5. Add this text:
   - **Title:** Notting Hill Gate and Bethnal Green hold up best at weekends
   - **Subtitle:** How an average weekend day compares with an average weekday in 2025 (%). Red: recommended. Grey: next best. Why it matters: where weekends stay busy, step-free access would be well used all week, not only for commuting.
   - **Text box at the bottom:** the three lines at the bottom of `figures/figure3.png`
6. Save the report. Take a screenshot and save it in this folder as `figure3.png`.

## Build the report

In a terminal in the main folder, run `uv run python build.py`. It creates `report.pdf`, with all five figures in order.
