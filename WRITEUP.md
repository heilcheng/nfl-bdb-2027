# The Bend Mirage

**Combine bend is mostly body weight, and what is left has not shown up as pressure**

## Two first-round rushers

Laiatu Latu and Jared Verse went four picks apart in the 2024 draft. Two months earlier both had run the Combine's hoop drill and pass-rush drill, where a lineman has to turn a corner at speed. Latu's turns earned the second highest Bend score among 117 defensive linemen in the 2023 to 2025 classes, at 0.62 g of lateral acceleration. Verse's score ranks 104th, at 0.51 g.

Since then Verse has pressured the quarterback on 15.4% of his pass rushes and Latu on 13.5%, with 12 sacks and 12.5. On an average NFL rush they corner about equally hard, at 0.28 g and 0.30 g.

![Figure 1](figures/fig1_bend_traces.png)

*Figure 1. Latu (top) and Verse (bottom) in the two Combine drills, and on the sack where each cornered hardest. The Combine and the games use different tracking systems, so compare shapes across columns and not shades.*

I ran the same comparison for every lineman in the data, with the tests committed before I looked.

## Why bend

Bend is scouting shorthand for staying fast through the turn to the quarterback: ankle flexion, a dipped inside shoulder, a flat path. Tracking sees one part of it, the lateral acceleration a player can hold. The stopwatch proxy is the 3-cone drill, and defensive linemen have largely stopped running it. In this dataset 64% have no 3-cone time, and all but one ran the hoop or pass-rush drill, both tracked ten times a second. If that tracking can stand in for the 3-cone, teams get an agility number for nearly every prospect.

I fixed three questions in a dated commit before computing any link between a Combine measure and an NFL one:

1. **Carry-over.** Does a lineman who corners harder at the Combine corner harder on NFL pass rushes?
2. **Production.** Does he get more pressure?
3. **Added value.** Does his bend improve predictions for a draft class the model has not seen?

Each is asked at a fixed weight.

## Measuring the same thing twice

**Combine Bend.** I differentiate the tracked positions with a Savitzky-Golay filter and keep the acceleration perpendicular to the direction of travel. A turn's score is the highest lateral acceleration the player sustains for half a second. A lineman has up to four turns (two arcs in the pass-rush drill, two loops in the hoop drill), each standardized within draft class and then averaged. Like Ferraz (2026), I report repeatability before any link: the four turns agree moderately (Cronbach's alpha 0.69). Among the 42 linemen who also ran the 3-cone, Bend correlates -0.71 with their time, and -0.50 once weight is removed from both.

**In-game cornering.** The same calculation for the same player on each NFL pass rush, from the snap to the throw or sack, averaged over his rushes. The host's pass-rush definition gives 25,172 regular-season rushes by 98 linemen, with a pressure rate of 10.3%. Between two halves of a player's games the measure correlates 0.93.

**Tests.** Carry-over is a rush-weighted regression of in-game cornering on Combine Bend across the 75 linemen with a Bend score and at least 50 rushes. The controls are weight, share of rushes from the edge and draft class. Intervals come from resampling players and p-values from permutation. Production is a rush-level logistic regression of pressure on Bend that controls for down, distance, alignment, weight and draft slot, with errors clustered by player. A random intercept for each player instead changes no conclusion. Added value is scored with one draft class left out at a time.

## The mirage

Combine Bend and in-game cornering correlate at 0.38 (Figure 2, left). Most of that is body weight.

Light linemen fill the top of the plot and heavy ones the bottom. Weight explains 24% of Combine Bend, and weight with alignment explains 82% of in-game cornering, because a 250 pound edge rusher runs an arc and a 320 pound tackle rarely does. In the regression, one standard deviation (SD) of Bend goes with 0.38 SD of cornering before the controls and 0.06 SD after (95% interval -0.09 to 0.20, p = 0.44). Alignment may itself reflect bend, since teams put their best benders outside, so I reran the test with weight alone and got 0.03 (-0.15 to 0.22).

![Figure 2](figures/fig2_mirage.png)

*Figure 2. Linemen with 50 or more NFL pass rushes, sized by rushes and colored by weight, as measured (left) and after weight, alignment and draft class are removed from both axes (right).*

The part left over is not settled. Within the variation that weight and alignment do not explain, Bend and cornering correlate at 0.13 (-0.19 to 0.42). That is larger than 0.06 only because the controls remove most of the spread in cornering. Both adjusted measures are noisy (reliability 0.54 for Bend and 0.81 for cornering), which caps any observable correlation near 0.66, so a moderate true link is not excluded. Among the 58 linemen who also ran the 40, a subset I looked at afterwards, the correlation is 0.33 (0.03 to 0.55, p = 0.06). Lateral acceleration rises with speed, and Bend correlates 0.55 with 40 top speed (0.22 after weight). Holding top speed fixed leaves 0.32 (-0.03 to 0.54, p = 0.09).

Against pressure the interval is tight. One SD more Bend goes with an odds ratio of 1.02 (0.97 to 1.07). It is 0.98 (0.92 to 1.05) without draft slot in the model, 0.99 (0.92 to 1.05) in the 40 subset, and 0.97 (0.92 to 1.03) there with top speed held fixed. After correcting for the noise in the Bend score, the upper end is 1.08, or at most 0.8 more pressures per 100 rushes. On held-out draft classes, adding Bend changed the R² for cornering by 0.000 (-0.04 to 0.05) and did not improve the log loss for pressure.

![Table 1](figures/table1_names.png)

*Table 1. The five highest and five lowest Bend scores among the 22 edge rushers with at least 150 pass rushes.*

## Burst and speed, through the same tests

I added two more traits, each measured from the 40-yard dash trace and again in games, and fixed their tests before running them (Figure 3).

Burst, the best one second of forward acceleration, behaves like Bend: 0.52 before adjustment and 0.12 after (-0.22 to 0.46). Top speed keeps more: 0.69 before and 0.29 after (-0.07 to 0.55, p = 0.09). Repeat 40s give nearly the same top speed (r = 0.97), so this trait serves as a positive control, and for linemen even it falls short of significance.

![Figure 3](figures/fig3_carry_over.png)

*Figure 3. Combine-to-game correlation for each trait, before adjustment (hollow) and after (filled, with 95% interval).*

## What goes with pressure

Of my eight pre-specified tests, one survives a Holm correction: tracked top speed against pressure, with an odds ratio of 1.18 per SD (1.07 to 1.30, corrected p = 0.008). Figure 4 sets it beside the official Combine numbers, which I added afterwards as description. The 40 time shows the same association (1.25, 1.12 to 1.40), and so does the broad jump (1.23, 1.09 to 1.39). The 3-cone (1.04) and the shuttle (1.09), for the minority who ran them, cannot be separated from zero. The speed association is clear inside (1.32, 1.13 to 1.55) and similar in direction on the edge (1.14, 0.99 to 1.32). Sprint times are also the Combine result that published studies most often tie to NFL performance (Kuzmits and Adams 2008; Cook et al. 2020; Rishis et al. 2023).

![Figure 4](figures/fig4_pressure.png)

*Figure 4. Odds ratio for pressure per SD of each Combine number, with weight, draft slot and situation held fixed.*

A tenth of a second off the 40 at the same weight and draft slot goes with 0.85 more pressures per 100 rushes (0.41 to 1.30), about three a season for a regular rusher.

Tracked top speed and the official 40 time correlate at -0.98, so the tracking tells a team nothing here that the stopwatch had not. Without draft slot in the model the official 40 holds at 1.31 (1.17 to 1.46), and the tracked version widens to 1.19 (0.99 to 1.42). With one draft class left out at a time, neither improved the held-out log loss by an amount I can separate from zero.

## Speed for linemen who skip the 40

Of the 118 linemen, 25 have no tracked 40, among them Will McDonald, Keion White and Tuli Tuipulotu. All of them ran position drills. A ridge regression, trained on linemen who did both, predicts 40-yard top speed from weight and the top speeds reached in six position drills. For linemen held out of the fit it explains 78% of the variance in 40 speed against 67% for weight alone, with a typical miss of 0.11 seconds of 40 time against 0.14. The gain is modest, and Pro Day times, which are not in this data, may do as well.

![Figure 5](figures/fig5_drill_speed.png)

*Figure 5. Left: drill speed against actual 40 speed for held-out linemen. Right: drill speed against NFL game speed, with linemen who skipped the 40 in orange.*

Drill speed carries over to game speed at 0.37 after adjustment (0.08 to 0.57). Its p-value of 0.02 becomes 0.14 under the Holm correction, and the 17 skippers with enough NFL rushes are too few to test alone (0.45, -0.36 to 0.76). Against pressure its odds ratio is 1.08 (0.94 to 1.24).

## What I would tell a team

- Adjust for weight before reading any drill-tracking number. Weight explains 24% to 69% of these Combine measures, and with alignment 67% to 90% of their game counterparts.
- Do not pay for Combine bend yet. Beyond weight I found no value in pressure (below about 0.8 per 100 rushes per SD), and whether it shapes how a lineman moves in games is unresolved.
- Speed is the Combine trait tied to pressure, most clearly for interior rushers, and the stopwatch already captures it.
- For a lineman who skips the 40, position drills estimate his speed somewhat better than weight alone.

## What the data cannot support

- With 75 linemen I have 80% power only for adjusted correlations of about 0.33 or more.
- Only players who reached an NFL roster appear, which narrows the range of every trait, and Combine drills are rehearsed and unopposed.
- Game tracking has no blockers, quarterback or ball, so in-game cornering cannot tell a clean win around the edge from a stunt or a rush run past the pocket. Pressure is the charted event, not a continuous measure from tracking like the one Inayatali et al. (2023) built, and the models have no control for scheme, coverage or time to throw.
- Every result here is an association.

## Pre-registration and corrections

The design and its four dated amendments are reproduced in the notebook's appendix. The first commit (40229e9) predates any Combine-to-NFL link. The primary tests came back null, and I kept that as the headline. Two corrections changed numbers. My first pass-rush definition included run plays, and fixing it barely moved the Bend result. My first game-speed measure grew with playing time, which had inflated the top speed carry-over from 0.29 to 0.60. The checks on alignment, reliability, draft slot and the 40 subset came after an outside review of a draft and are exploratory. After finishing I found a public notebook by Solanki (2026) arguing that speed carries over and bend does not for edge rushers. The two analyses are independent.

## References

Papers cited:

- Cook J, et al. J Strength Cond Res 2020;34(9):2492.
- Kuzmits FE, Adams AJ. J Strength Cond Res 2008;22(6):1721.
- Rishis E, et al. J Sports Sci 2023;41:217.

Concurrent public work:

- Solanki A. Speed Travels, Bend Doesn't: Corner Physics BDB27. Kaggle notebook, 2026.

Winning Big Data Bowl writeups that shaped this one:

- Ferraz L. Ghostbusters: Back off man, I'm a Data Scientist! 2026. Repeatability before any link.
- Chang M, et al. Uncovering Missed Tackle Opportunities. 2024. Named players as a check on a new metric.
- Inayatali H, et al. Between the Lines: How Do We Measure Pressure? 2023. Pressure measured from tracking.
