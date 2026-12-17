# The Bend Mirage

![The Bend Mirage: Combine bend against NFL cornering, before and after weight and alignment](figures/banner.png)

A side project: can tracking data from the NFL Scouting Combine tell you which pass rushers can turn the corner on Sundays? Mostly, no. This repo holds the analysis, the code and every figure.

## The competition

The [NFL Big Data Bowl](https://operations.nfl.com/gameday/analytics/big-data-bowl/) is the NFL's yearly analytics competition, run on Kaggle. The league releases player tracking data, the x and y position of every player ten times a second, and asks entrants for new football insight from it. Entries are writeups of at most 2,000 words with a reproducible notebook, scored on football value (30%), data science (30%), writing (20%) and visualisation (20%).

The [2027 edition](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027) adds something new: tracking from the Scouting Combine, the February event where college prospects run drills in front of every NFL team. For the first time the same players can be followed from those drills into three seasons of NFL games (the 2023 to 2025 draft classes). The theme is how the two connect. I entered the University Track.

- My writeup on Kaggle: [The Bend Mirage](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027/writeups/new-writeup-1797456458999)
- The writeup as a file: [`WRITEUP.md`](WRITEUP.md)

## Intro

In scouting language, *bend* is a pass rusher's ability to stay fast while turning the corner toward the quarterback: dipping the inside shoulder, flattening the path, not drifting wide. It is one of the most prized traits for an edge rusher and one of the hardest to measure.

The traditional stopwatch proxy is the 3-cone drill, but most defensive linemen now skip it. In this data 64% have no 3-cone time. Nearly all of them did run two drills built around turning, the hoop drill and the pass-rush drill, and both are tracked. So the question was simple:

> If I measure bend from the tracking of those drills, does it carry over to how a player moves in NFL games, and does it go with getting to the quarterback?

Two first-round picks from 2024 show why the question is interesting. Laiatu Latu had the second highest Combine bend score of 117 linemen. Jared Verse ranked 104th. In the NFL they corner about equally hard, and Verse pressures the quarterback slightly more often.

![Figure 1: Latu and Verse in the Combine drills and on an NFL sack](figures/fig1_bend_traces.png)

*Each path is colored by how hard the player is turning. Left and middle: the two Combine drills. Right: the NFL sack where each cornered hardest.*

## The notebook

Everything is reproduced by one script, [`notebook/bend_notebook.py`](notebook/bend_notebook.py), which runs from the raw competition files to every number, table and figure here. The same script, as submitted, is a public Kaggle notebook: [The Bend Mirage: code and appendix](https://www.kaggle.com/code/haileycheng/the-bend-mirage-code-and-appendix). The repo version adds one last section that draws the banner and the weight figure for this page.

The competition data cannot be redistributed, so it is not in this repo. To run it yourself, download the files from the [competition data page](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027/data) into `data/nfl-big-data-bowl-2027/`, then:

```bash
uv venv .venv && uv pip install --python .venv/bin/python pandas polars pyarrow numpy scipy matplotlib statsmodels scikit-learn patsy jupytext
```

```bash
BDB_DATA=data/nfl-big-data-bowl-2027 BDB_OUT=nb_out MPLBACKEND=Agg .venv/bin/python -I notebook/bend_notebook.py
```

A full run takes about 20 minutes on a laptop (`BDB_FAST=1` gives a 4 minute check with fewer resamples). Numbers land in `nb_out/results.json` and figures in `nb_out/figures/`.

## Methodology

**Measuring bend.** From the tracked positions I compute velocity and acceleration with a Savitzky-Golay filter, then keep only the acceleration perpendicular to the direction of travel: how hard the player is turning. A turn's score is the highest lateral acceleration he holds for half a second, in g. Each lineman has up to four turns (two arcs in the pass-rush drill, two loops in the hoop drill), which I standardize within draft class and average into one **Combine Bend** score.

**Measuring the same thing in games.** I run the identical calculation on every NFL pass rush, from the snap to the throw, sack or fumble, and average it over a player's rushes. That gives **in-game cornering**. The data has 25,172 regular-season pass rushes by 98 linemen.

**Checking the measures first.** Before linking anything I checked that each measure is stable. A lineman's four Combine turns agree moderately (Cronbach's alpha 0.69), and in-game cornering from one half of a player's games correlates 0.93 with the other half.

**The tests.** I fixed three questions before looking at any Combine-to-NFL link:

1. **Carry-over.** Does Combine Bend predict in-game cornering? A regression across the 75 linemen with at least 50 rushes, weighted by rushes, controlling for body weight, how often they line up on the edge, and draft class.
2. **Production.** Does Combine Bend go with pressure? A model of every pass rush, controlling for down, distance, alignment, weight and draft slot.
3. **Added value.** Does Bend improve predictions for a draft class the model has never seen?

Intervals come from resampling players, p-values from permutation, and a Holm correction covers all eight tests once I added burst and top speed as comparison traits.

**Pre-registration.** The design, with four dated amendments, is in [`DESIGN.md`](DESIGN.md). The dated commit log of the design file, reproduced in the appendix of the [Kaggle notebook](https://www.kaggle.com/code/haileycheng/the-bend-mirage-code-and-appendix), shows the tests were fixed before any link between a Combine number and an NFL one. The main tests came back null and I kept that as the headline.

## Results

**The raw correlation looks promising.** Combine Bend and in-game cornering correlate at 0.38.

**It is mostly body weight.** Light linemen score well in the turning drills, and light linemen also play on the edge, where rushers run wide arcs. Heavy interior linemen do neither. Weight explains 24% of Combine Bend, and weight with alignment explains 82% of in-game cornering.

![Weight against Combine Bend and against in-game cornering](figures/fig6_weight.png)

Take weight, alignment and draft class out of both measures and the relationship nearly disappears: 0.06 standard deviations of cornering per standard deviation of Bend, with a 95% interval of -0.09 to 0.20.

![Figure 2: Combine Bend against NFL cornering, raw and adjusted](figures/fig2_mirage.png)

*Linemen with 50 or more NFL pass rushes, sized by rushes and colored by weight. Left: as measured. Right: after weight, alignment and draft class are removed from both axes.*

**The same thing happens to other traits.** Burst, the best one second of forward acceleration in the 40-yard dash, drops from 0.52 to 0.12. Top speed holds up better, from 0.69 to 0.29, which makes sense because it is the most repeatable measurement of the four.

![Figure 3: carry-over correlations for four traits](figures/fig3_carry_over.png)

**Bend does not go with pressure.** One standard deviation more Bend goes with an odds ratio for pressure of 1.02 (0.97 to 1.07). Even at the top of that range, after correcting for noise in the score, it is worth at most 0.8 extra pressures per 100 rushes. Of the eight tests, the one that survives correction is tracked 40-yard top speed, at 1.18 (1.07 to 1.30), and the official 40 time shows the same thing.

![Figure 4: pressure odds ratios per SD of each Combine measure](figures/fig4_pressure.png)

*Tracked Combine measures in blue, official stopwatch and tape numbers in orange. A value of 1.0 means no association.*

**A small practical win.** 25 of the 118 linemen have no tracked 40, but all of them ran position drills. Their top speeds in the position drills, plus weight, predict 40 speed for held-out players with R² 0.78, against 0.67 for weight alone.

![Figure 5: drill-based speed estimate](figures/fig5_drill_speed.png)

**Names, for the curious.** The five highest and five lowest Bend scores among edge rushers with at least 150 NFL pass rushes. If anything the low group, which includes Will Anderson and Will McDonald, pressures the quarterback more often (13.1% of rushes on average, against 10.5%).

![Table 1: highest and lowest Bend scores among edge rushers](figures/table1_names.png)

## Insights

- **Adjust for weight before reading any drill-tracking number.** Weight explains 24% to 69% of the Combine tracking measures here, and with alignment 67% to 90% of their game counterparts. A raw correlation between a drill and a game stat is often just a correlation with size.
- **Combine bend is not worth paying for yet.** Beyond weight it shows no value for pressure. Whether it shapes how a lineman moves in games is unresolved: both measures are noisy, and 75 players only give enough power to detect adjusted correlations of about 0.33 or more.
- **Speed is the Combine trait that travels**, most clearly for interior rushers, and the stopwatch already captures it.
- **For linemen who skip the 40, position drills give a better speed estimate than weight alone.**

What the data cannot say: only players who made an NFL roster appear, game tracking has no blockers or scheme context, and every result is an association. The full caveats, references and corrections are in [`WRITEUP.md`](WRITEUP.md).
