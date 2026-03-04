# PISA 2018 Replication

## What this is

This is an attempt to verify a chart that [Cremieux](https://x.com/cremieuxrecueil) posted, which shows PISA scores by country with the United States additionally broken out by racial group. The claim is that when you do this, several US racial subgroups rank higher than most countries — making the US look like a stronger performer than its overall average suggests.

## Why we used 2018 data

The most recent PISA cycle with a national US sample is PISA 2022, but the NCES public-use file with racial/ethnic identifiers for US students was not available online at the time we did this. We therefore used the PISA 2018 data, for which both the OECD international file and the NCES public-use file (including the `RACETHC` variable) are publicly available.

The resulting chart looks broadly similar to the one Cremieux posted, and the basic pattern holds: US White and Asian subgroups score comparably to high-performing European and Asian countries when examined separately.

## What this does not mean

Reproducing the chart is not an endorsement of the analytical approach.

Breaking students out by race before comparing them internationally is a methodological choice that requires justification. If you segment any population along an axis — race, parental income, shoe size — and then compare the segments internationally, you will almost always find that some segments outperform the national average. That is not automatically informative.

To make this analysis meaningful you need a theory. Why is racial/ethnic group membership the right variable to condition on here? What causal or structural story does it tell? Without that, the exercise risks being a rhetorical move dressed up as data analysis — selecting a cut of the data that produces a flattering picture without explaining why that cut is the appropriate one.

The chart replicates. The interpretation is a separate question.

## Data sources

- **OECD PISA 2018 international student file**: [webfs.oecd.org](https://webfs.oecd.org/pisa2018/SPSS_STU_QQQ.zip)
- **NCES PISA 2018 US public-use data**: [nces.ed.gov](https://nces.ed.gov/pubs2021/data/2021019_rawdata.zip)

## Running it

```bash
uv run main.py
```

This will download the data (a few GB), compute weighted means across the 10 plausible values for each domain, and save `figure.png` and `results.csv`.
