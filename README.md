# Which three Tube stations should be studied for step-free access?

Transport for London (TfL) can study three stations on the Central and Piccadilly lines. This project recommends which three, using five figures.

**Recommendation: Bethnal Green, Leytonstone and Notting Hill Gate.** Step-free access there would help 74,231 residents who have no other step-free station within 1 km, including 9,368 disabled residents.

**Report:** [report.pdf](report.pdf) · **Code and data:** https://github.com/khayolbekovan-code/step-free-tube-studies

## The five figures

| | Question | Answer | Made in |
|---|---|---|---|
| 1 | Where is step-free access still missing? | 47 of 101 have none, and no plans for it | Python |
| 2 | Is today's footfall a long-standing pattern or a recent change? | Only Notting Hill Gate matches the Tube overall | Python |
| 3 | Are the stations busy at weekends as well as on weekdays? | Notting Hill Gate and Bethnal Green hold up best | Python |
| 4 | Which upgrades would reach people with no other option nearby? | At the three recommended stations | Python |
| 5 | Which three stations should TfL study next? | Bethnal Green, Leytonstone and Notting Hill Gate | Python |

![Figure 1: which stations have step-free access](figures/figure1.png)
![Figure 2: footfall since 2017](figures/figure2.png)
![Figure 3: weekend use compared with weekdays](figures/figure3.png)
![Figure 4: who would gain access](figures/figure4.png)
![Figure 5: map of the three recommended stations](figures/figure5.png)

All five are in [report.pdf](report.pdf), one per page. Power BI versions of Figures 2 and 3 can replace the Python ones: see [powerbi/README.md](powerbi/README.md).

## How the stations were chosen

1. Start with all 101 stations on the two lines.
2. Remove those that are fully or partly step-free, and those where TfL already has a study or a scheme. That leaves 47.
3. For each, count the residents within 1 km who have no other step-free station within 1 km, now or planned.
4. Recommend the three with the most residents, and check them against footfall and weekend use.

## Limits

- **Distance:** 1 km is a straight line, not a walking route. Using 1.2 km gives the same three stations. At 800 m, Mile End replaces Leytonstone. Bethnal Green and Notting Hill Gate stay in the top three at all three distances.
- **No double counting:** the three stations are at least 6 km apart, so no resident is counted twice.
- **Estimates:** residents are counted by census area (LSOA). A whole area is counted in or out by its centre.
- **Close to the 1 km line:** one census area (E01035670, 4,279 residents) has its centre almost exactly 1 km from Bethnal Green. Without it, Bethnal Green would help 21,925 residents. It would rank third, behind Leytonstone (25,846) and Notting Hill Gate (22,181) but ahead of Northfields (20,249), so the three recommended stations would stay the same.
- **Recalculated from the sources:** on 30 December 2026 the yearly footfall, the weekend percentages, and the resident counts for all eight leading stations were worked out again from the TfL and Census files. They match, apart from areas within a few metres of a 1 km line, which depend on how station locations are rounded. Counting one such area would raise Gants Hill from 19,839 to 21,618. That is still below all three recommended stations, even with Bethnal Green at its lower figure of 21,925.
- **Station checks:** the access status of all 101 stations was checked against TfL's step-free Tube guide (December 2026). Two were corrected: West Ruislip and Hounslow West.
- **National Rail:** these stations count as step-free only when all their platforms are.
- **Whitechapel:** Bethnal Green is 0.9 km from this step-free station. Only residents more than 1 km from any step-free station are counted.
- **One line:** all three stations are on the Central line. Northfields is the best option on the Piccadilly line.
- **Disabled residents:** counting only them, Gants Hill (2,381), Southgate (2,336) and Northfields (2,271) would rank just ahead of Notting Hill Gate (2,233). Notting Hill Gate is recommended because it helps more residents overall and is much busier.
- **Cost:** this is not assessed. That is what a feasibility study is for.

## Rebuild it

This project uses [uv](https://docs.astral.sh/uv/), which creates the Python environment for you. In a terminal in this folder, run:

```bash
uv sync --locked
uv run python build.py
```

The first command sets up Python 3.12 and the exact package versions in `uv.lock`. The second draws the figures and builds `report.pdf`.

To test other stations, change `PICKS` in `src/common.py`, then check that the titles of Figures 2 and 3 still hold.

Sources and column definitions are in [data/README.md](data/README.md).
