# Design and pre-registration

Written and committed on 2026-12-17, before I computed any relationship between a Combine measure and an NFL outcome. Everything in the "Fixed before looking" section was decided using Combine data alone (rep to rep repeatability) or game data alone (split-half repeatability). The commit history is the timestamp.

## The idea in one paragraph

Scouts talk about "bend" for pass rushers: can he stay fast while turning the corner to the quarterback. The stopwatch proxy for it is the 3-cone drill, and most defensive linemen no longer run it. In this dataset 63 percent of the defensive line group has no 3-cone time. Nearly all of them still ran two position drills that are pure cornering tests: the pass-rush drill (one arc to the left, one to the right) and the hoop drill (a figure eight around two hoops). With 10 Hz tracking I can measure how hard each player corners in those drills as lateral acceleration, in g. I then ask whether that number carries over to how hard he corners on real NFL pass rushes, and whether it says anything about pressure, beyond weight, the 40 and draft slot.

## Why this one (against the scoring rubric)

- Football (30%): bend is a word every defensive line coach uses and nobody measures. The drills are ones the Combine already runs, so the number costs nothing to collect. It also fills a hole left by 3-cone opt-outs. Edge and interior alignment, blitzes and game situation are handled at the play level.
- Data science (30%): the metric is physics, with no parameter fitted to an NFL outcome. The test is pre-registered, the validation is by draft class, and the unit of resampling is the player.
- Writeup (20%): one trait, one chain: drill, game movement, pressure.
- Visualization (20%): the drills draw themselves (arcs and a figure eight colored by lateral g), and the game link can be shown on real rush paths.

## Candidates I considered

1. Primary: defensive line bend from the hoop and pass-rush drills (this document).
2. Backup A: offensive line pass sets and the mirror drill (lateral quickness in the tracking) against pressure probability allowed. About 67 linemen have 100 or more pass-blocking snaps.
3. Backup B: receivers in the gauntlet (speed held and how straight the line is) against separation and yards after catch over expected. No ball frames exist for the gauntlet, so catch timing cannot be recovered, which weakens it.

I only move to a backup if the primary fails its pre-registered tests, and if that happens the writeup will say so and report the primary as a null.

## What I looked at before fixing the design

- Drill geometry plots and unit checks for the Combine tracking.
- Rep to rep repeatability of several candidate cornering measures inside the Combine data (left arc against right arc, hoop left loop against right loop, pass-rush drill against hoop).
- Correlation of the candidates with Combine weight, 40 and 3-cone (all Combine-side).
- Split-half and season to season repeatability of in-game cornering on pass-rush snaps (game-side only).
- Counts of players and snaps.

I did not compute any correlation or model between a Combine tracking measure and any NFL measure before this commit.

## Fixed before looking

### Population

Players whose `combine_position` is DL (118) with at least two measured turns at the Combine. NFL side: regular-season snaps where `player_get_off` is not null (the pass-rush snaps) and `lined_up_position` is EDGE or INTERIOR_LINE. Preseason is excluded. Postseason is a robustness check only.

### Combine metric: Bend

For each rep, positions are differentiated with a Savitzky-Golay filter (7 frames, quadratic). Lateral acceleration is the component of acceleration perpendicular to velocity. A turn's score is the peak of the 0.5 second (5 frame) rolling mean of lateral acceleration in the direction of the turn.

Each player has up to four turns: pass-rush drill left arc, pass-rush drill right arc, hoop left loop, hoop right loop. Each turn type is z-scored within draft year across the DL group. Bend is the mean of the available z-scores. For display I also report it in g (mean of the raw peaks over the four turns) for players with all four.

Repeatability measured before fixing: left arc against right arc r = 0.45 (n = 106), pass-rush drill against hoop r = 0.44 (n = 109), four-item Cronbach alpha 0.69 (n = 98). Correlation of the pass-rush drill component with the official 3-cone time, among the 42 who ran it, about -0.7.

### Game metric: in-game cornering

For each pass-rush snap, from the `ball_snap` frame to the first of pass forward, sack, run, fumble, or 5 seconds: peak of the 0.5 second rolling mean of absolute lateral acceleration, same filter as the Combine. A player's in-game cornering is the mean of that over his pass-rush snaps. Split-half reliability measured before fixing: 0.73 for edge snaps, 0.67 for interior snaps, 0.89 pooled.

### Outcome: pressure

A pressure is a pass-rush snap with `time_to_pressure` not null. Secondary outcomes: `quick_pressure`, sacks.

### Hypotheses and tests

- H1 (the trait transfers): players with higher Combine Bend corner harder on NFL pass rushes. Test: player-level regression of in-game cornering on Bend, controlling for Combine weight, share of snaps aligned at edge, and draft class, weighted by pass-rush snaps, players with at least 50 pass-rush snaps. Statistic: the standardized coefficient on Bend, with a player bootstrap 95% interval and a permutation p-value.
- H2 (it matters for production): higher Bend goes with a higher pressure rate. Test: play-level logistic regression of pressure on Bend with controls for alignment, blitz, down, distance, weight and log draft pick (undrafted set to pick 260), standard errors clustered by player. Statistic: odds ratio per one SD of Bend with a 95% interval.
- The two primary p-values are Holm corrected.
- H3 (it adds to the stopwatch): leave-one-draft-class-out prediction of in-game cornering and of pressure rate, with and without Bend, on top of a baseline of weight, 40 (with a missing flag), 10-yard split and draft pick. Reported as the out-of-sample change in R squared (cornering) and log loss (pressure), with bootstrap intervals. Also: Bend against the 3-cone head to head among players who have both, and Bend alone among players with no 3-cone.

### Secondary and exploratory (labelled as such in the writeup)

- Edge only and interior only splits.
- In-game cornering against pressure rate (the second link of the chain).
- Left against right asymmetry at the Combine against left and right cornering in games.
- Rookie season only.

### What would make me call it a null

If the H1 interval includes zero, the trait does not demonstrably transfer and the headline is a null. If H1 holds and H2 does not, the writeup says that bend carries over to game movement but that this sample cannot show a production effect, and gives the interval.

## Known weak points going in

- About 75 players with 50 or more pass-rush snaps. Pressure rate is noisy at these snap counts, so H2 has low power.
- Only drafted or signed players who reached NFL rosters are in the data. Range restriction pulls correlations toward zero and selection on draft capital can bias them either way.
- The Combine and game tracking come from different systems, so absolute g values are not comparable across the two. I only compare rank and standardized values.
- No blocker or ball tracking in games, so I cannot tell a clean corner from a stunt or from being washed past the pocket.
- The 2025 class has one NFL season.

## Amendment 1 (2026-12-17, after the primary tests, before any new link was computed)

### What happened

The three primary tests on Bend came back null (results/primary.json, commit 3b05277). The raw correlation between Combine Bend and in-game cornering is 0.36, and it drops to a standardized coefficient of 0.04 (95% interval -0.09 to 0.15) once weight, alignment and class are in the model. Weight and edge share alone explain 85 percent of the player to player variation in in-game cornering. Pressure: odds ratio 1.02 per SD (0.97 to 1.07). Out of sample, adding Bend made the prediction slightly worse.

I am keeping that result as the centre of the entry. The host confirmed on the forum that a null link is a valid submission. I am not switching position groups to hunt for a positive.

### What I add, and why

The bend result raises an obvious question: is it bend that fails to carry over, or does nothing about a lineman's Combine movement carry over once you know what he weighs and where he lines up? To answer that I add two more matched traits for the same players, measured the same way at the Combine and in games, and run them through exactly the same model as H1 and H2. I have computed nothing linking these Combine measures to any NFL measure before this commit. I have looked at their rep to rep repeatability inside the Combine data, and at the split-half reliability of in-game burst (0.9).

- Top speed. Combine: maximum speed in the 40-yard dash from tracking, mean over attempts, z-scored within draft year (rep to rep r = 0.97, correlation with the official 40 time -0.98, n = 93). Game: mean of the player's five highest single-play maximum speeds on regular-season snaps, using the provided speed column.
- Burst. Combine: peak of the 1.0 second rolling mean of forward acceleration in the 40-yard dash, mean over attempts, z-scored within draft year (rep to rep r = 0.69). I use the 1.0 second window at the Combine because it was the more repeatable of the two I tried (0.5 second: 0.61). Game: mean over pass-rush snaps of the peak 0.5 second rolling mean of forward acceleration between the snap and the throw, as already computed.

Tests, same as before: T2 (burst carries over) and T3 (top speed carries over) use the H1 model (controls: weight, edge share, class; weighted by snaps; at least 50 pass-rush snaps; player bootstrap; permutation p). For each trait I also run the H2 pressure model and the H3 leave-one-class-out comparison. Holm correction now runs over all tests of this kind in the entry: H1, T2, T3 for carry-over and the three pressure models.

For every pair the writeup will show the raw correlation next to the adjusted coefficient, since the gap between the two is the point.

I expect top speed to carry over, since the Combine measure is close to perfectly repeatable. I expect it to add nothing beyond the official 40 time, because the two are almost the same number. I have no strong prior on burst.

### Also planned, labelled exploratory

- Is in-game cornering a real, stable trait once weight and alignment are removed (split-half reliability of the adjusted value), and does it go with pressure when the two are measured in different games?
- The secondary analyses already listed above.
- The top speed and burst pairs for the other position groups, as a check that the pattern is not special to linemen.

## Amendment 2 (2026-12-17, after the Amendment 1 results)

### Results so far (results/amend1.json, results/secondary.json)

- Burst does not carry over: adjusted coefficient 0.05 (-0.13 to 0.22), raw correlation 0.55.
- Top speed carries over: adjusted coefficient 0.75 (0.39 to 1.07), raw correlation 0.68, and it goes with pressure (odds ratio 1.18 per SD, 1.07 to 1.30, Holm-adjusted p 0.006). The official 40 time does the same job (odds ratio 1.25).

### A flaw I found in my own game measure

The game top speed I fixed in Amendment 1, the mean of a player's five fastest plays, grows with the number of plays he has. Faster prospects are drafted higher and play more, so that measure can inflate the carry-over. The leave-one-class-out numbers for top speed looked inconsistent, which is how I noticed. From here on the main game top speed is the 97.5th percentile of a player's single-play maximum speeds (regular season, at least 100 plays), which does not grow with playing time. I will report the five-fastest version next to it and say which one was fixed first.

### One more test, fixed before running

T4, speed without the 40. About one in five linemen here did not run the 40, and every one of them ran the position drills. I build a "drill speed": a ridge regression that predicts a player's 40-yard top speed from his top speeds in the position drills, fitted only on linemen who ran both, tuned by cross-validation inside the Combine data. For players who ran the 40 I use the out-of-fold prediction, so nobody's drill speed has seen his own 40. T4 asks whether drill speed carries over to game top speed (H1 model) and to pressure (H2 model). I will also report how much the drills add to predicting the 40 beyond weight alone, which is a Combine-only question.

No link between drill speed and any NFL measure has been computed before this commit.

## Amendment 3 (2026-12-17): corrections, and what was added after seeing results

Corrections to my own work, none of which changes a conclusion:

- Pass-rush snap definition. I fixed "any snap with a get-off time" as the pass-rush snap. The host's forum answer defines a pass-rush opportunity as a dropback on which `blitzing` is True, and about a quarter of my snaps were run plays under that reading. The writeup uses the host's definition as the main one and reports my first definition next to it. Bend under the host's definition: adjusted coefficient 0.06 (-0.10 to 0.19), pressure odds ratio 1.02 (0.97 to 1.07).
- Game top speed. As described in Amendment 2, the main measure is now the 97.5th percentile of single-play top speeds. With it the top speed carry-over for linemen falls from 0.75 to about 0.3, with an interval that touches zero.
- A bug in my leave-one-class-out scoring for the Amendment 1 traits (it scored against the cornering column). Fixed in commit after b813786. The primary bend numbers never used the broken path.

Added after seeing results, so exploratory:

- The top speed pair in the other four position groups.
- The size of the speed and pressure association in pressures per season.
- Leave-one-class-out log loss for pressure with and without Combine top speed.

## Amendment 4 (2026-12-17): checks added after an outside review of the draft

A reviewer read the draft writeup and raised points that I answer with further checks. All of these were added after seeing the main results, so they are exploratory and labelled that way.

- Alignment may be a consequence of body type and of where teams put their best benders, so I also run the bend carry-over test with weight and class only.
- Reliability of both measures after weight (and alignment) are removed, and the ceiling that reliability puts on any adjusted correlation. Amendment 1 planned the game side of this.
- Lateral acceleration is speed squared over turn radius, so I report how Combine Bend relates to Combine top speed and to the 3-cone time after weight, and the bend carry-over test with Combine top speed as an extra control.
- The pressure models without draft slot, since slot comes after the Combine.
- Leave-one-class-out log loss for pressure, with and without each measure.
- The Holm correction now covers all eight tests (four measures, carry-over and pressure). Before this it covered six and left drill speed out.
