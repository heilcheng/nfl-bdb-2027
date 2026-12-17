# 02. Past Big Data Bowl winners and finalists: what they did

Compiled 2026-12-17. Plain notes. Every detail below was seen on the page named, or on a search result snippet (marked as such). Access labels: "read in full" = I read the whole rendered page text; "skimmed" = part of the page text was missing or only partly read; "only abstract seen" = only a summary or search snippet.

Method note: Kaggle notebooks (2021 to 2025) render inside an iframe, so I opened the iframe URL and read its text. Kaggle writeups (2026) rendered directly. Figure counts come either from the author's own stated count or from counting embedded images on the page (images only, so animations, YouTube embeds and interactive plots are listed separately where I saw them). Word counts are the author's stated count when given, otherwise my rough estimate, labelled as such. operations.nfl.com pages returned 404 or were blocked for every URL I tried, so official recap lists were taken from nfl.com news, Kaggle and search snippets.

Entries read: 15 (14 read in full, 1 skimmed).

---

## Part A. Entry notes

### A1. 2026: "Ghostbusters: Back off man, I'm a Data Scientist!" (read in full)
- Authors: Lucca Ferraz (solo, Rice University). Year 2026, University Track. Result: Grand Prize (the Kaggle winners page lists it as both Grand Prize and University Track finalist).
- URL: https://www.kaggle.com/competitions/nfl-big-data-bowl-2026-analytics/writeups/ghostbusters-back-off-man-im-a-data-scientist
- Idea and metric: compare where a defender actually was when the ball arrived with a distribution of "ghost" defenders (what other NFL defenders would have done), then score the difference through a catch probability model. Metric: SLIME (Shrinkage Latent Impact Model Estimate), the defender random effect from a mixed model of "Player Positioning Added Value". A second quantity, Player Catch Point Added Value, is used as a contrast.
- Framing: opens with a one-line pun hook, then a concrete play (Burrow to Higgins, Grant Delpit in coverage, 3rd and 5), says any coach can see Delpit played it well, then asks whether we can quantify his movement while the ball is in the air. Explains why the raw outcome (catch or not) is noisy before proposing the fix.
- Metric design: Random Forest Conditional Density Estimation builds the ghost distribution of defender location at catch time (borrowed from the NFL Ghosts paper by Yurko et al., credited in the text). An XGBoost catch probability model (lowest Brier score under leave-one-week-out cross validation, compared with lasso, random forest and a three-input logistic baseline). Credit = actual catch probability minus expected catch probability over the ghost distribution. Delpit example: 35% actual vs about 59.5% expected. Mixed-effects model with random effects for offensive player and defender to shrink noisy estimates.
- Validation: leave-one-week-out CV for the model; intraclass correlation table (defender total ICC 0.016 positioning vs 0.0004 catch point); a new variance-share measure they named ECTOPLASM; honest statement that most variance is noise; face validity (DaRon Bland and Jaylon Johnson, both 2023 All-Pro, near the top; run-stopping linebackers at the bottom); team-level plot showing lower average SLIME relates to more pass breakups. Process metric (does not use the result) still tracks completion percentage allowed.
- Figures: 5 embedded images (conditional density map for one play, catch-probability map over ghost locations, ICC and top/bottom tables, team plot) plus one text table. Field-diagram heatmaps for a named play, a top-and-bottom-five table, and a team scatter.
- Length and structure: roughly 1,300 to 1,500 words (my estimate, not stated). Headings: Introduction, Methodology (Ghost Defenders, Catch Probability Model, Assigning Player Credit, Computing Player Skill Estimates), Results (ICC and ECTOPLASM, SLIME scores), Discussion. No separate appendix; code on GitHub, R files attached to the writeup. Author named the metrics with backronyms (SLIME, ECTOPLASM) in keeping with the Ghostbusters theme.
- Limitations admitted: only the closest defender is credited, ignoring other defenders and scheme; measured at a single end moment rather than continuously through the flight. Also states most variance is irreducible noise.
- Comment thread note: a reader asked whether ghosts are league-average or player-specific, whether SLIME can split man and zone; the author had not answered in the comments I saw.

### A2. 2026: "Visualizing Contested Space to Optimize Defensive Outcomes After the Pass" (read in full)
- Author: Ameya Velankar (Kaggle handle aVelank). 2026, University Track, finalist.
- URL: https://www.kaggle.com/competitions/nfl-big-data-bowl-2026-analytics/writeups/new-writeup-1763346815984
- Idea and metric: Contested Space Diagrams (CSD), turned into tackle probability fields (TPF) that predict yards after catch (YAC) and completion and let you search alternative defensive alignments.
- Framing: "the essence of football is strategically gaining and conceding space"; says Voronoi diagrams show who owns space but not by how much; then the aggressive versus conservative defender dilemma with a named Giants and Eagles play.
- Metric design: softmax over arrival-time differences between ball carrier and each defender gives a control value; physics-based time-to-reach model (acceleration limits, centripetal limit, max speed); logistic regression of immediate-tackle outcome (YAC under 1 yard) on mean contested space along the optimal path (n=12,470 catches); expected YAC from path survival probabilities; completion model on 13,490 throws.
- Validation: logistic fit monotonic, p much less than 0.01, AUC about 0.635 for tackle and 0.636 for completion, calibration plot of predicted vs observed tackle rate; checked insensitivity to the smoothing parameter beta; admitted a sampling-bias overestimate of catch probability. Case study of one play with about 100,000 simulated alternative alignments: actual defender alignment 1.65 expected YAC vs 1.64 optimum, which they use to diagnose that the failure was strategy, not angles. Result matches a known coaching principle (one defender attacks the ball, one protects YAC).
- Figures: 6 numbered figures plus Table 1; 7 embedded images; 2 iframes. Field-space heatmaps and side-by-side diagrams for a split-defender toy system, then a real play.
- Length and structure: estimated about 1,700 words of body text (page text including comments about 2,100); equations inline. Headings: Abstract, Introduction, Visualizing Contested Space, Tackle Probability Fields, Predicting YAC, Accounting for PBUs, CSDs for Coaching (Rapid Diagnosis, Player Evaluation, Defensive Optimization), Conclusion. Code in notebooks and GitHub. Abstract at the top, which the other writeups mostly lacked.
- Limitations admitted: only a note about sampling bias in catch probability; conclusion lists future extensions (sidelines, blockers, run game). It did not discuss uncertainty on the TPF fit beyond AUC.

### A3. 2026: "Path Against The Pass" (read in full)
- Authors: Jack Sullivan, Shekhar Shah. 2026, University Track, finalist.
- URL: https://www.kaggle.com/competitions/nfl-big-data-bowl-2026-analytics/writeups/new-writeup-1765813974702
- Idea and metric: compare a defender's actual path to the ball with a geometric straight-line "optimal" path, using a transformer completion model scored frame by frame. Metric: Completion Probability Added (CPA), summarised per player as CPAA (Completion Probability Added Above Average) from a mixed-effects model.
- Framing: opens on the 2023 DaRon Bland interception (pick six, 9.53 EPA), notes the defender ceded about 4 yards of separation at release and closed it, then says the project is about how receiver and defender interaction drives catch probability.
- Metric design: filters to plays with one targeted defender and at least 4 yards of separation at release; optimal path preserves the defender's actual frame speeds but points to the ball landing spot; Frechet distance; three-token transformer encoder (receiver, defender, context) trained on about 47,000 frames; mixed model with coverage, pass length, play action and frames as fixed effects and defender as random intercept; separate fits for DBs and LBs.
- Validation: play-level 80/10/10 split to avoid leakage; 80.3% last-frame accuracy vs 74% base rate and 78% for the nflfastR model they fed in; named examples (Cisco, Bell) read against film; the authors say they were "not blown away" by the accuracy gain and lean on the animations. Face validity of top players (Witherspoon, Bernard, Winfield, Brooks).
- Figures: 7 embedded images and 3 iframes (animations of probability along a play). Animations of probability over time are the core evidence.
- Length and structure: estimated 1,600 to 1,800 words (not stated). Headings: Introduction, Data Preparation, Model Architecture, Model Results, Visualization and Analysis, Player Evaluation, Conclusion and Future Improvement, Acknowledgements.
- Limitations admitted: no velocity, acceleration or orientation in the output frames (positions only); straight-line path is only a proxy (Vonn Bell beat it).

### A4. 2026: "The Decision Point" (read in full)
- Authors: Connor Thompson, Grant Nielson, Evan Miller, Evan West. 2026, Broadcast Visualization Track, finalist.
- URL: https://www.kaggle.com/competitions/nfl-big-data-bowl-2026-analytics/writeups/the-decision-point
- Idea: a broadcast graphic that shows a defender's reachable region at the throw, the model-optimal spot to minimise completion and the spot to maximise interception, against where he actually went. No player ranking metric.
- Framing: two phases of a DB's job (pre-throw positioning, pursuit after throw); picks phase two; poses the question "where should he go?".
- Metric design: reachable region from the 2019 Burris trajectory method (credited); small neural network gives outcome probabilities on a heatmap of defender minus receiver x and y offsets; out routes only.
- Validation: none beyond two worked plays (Peters on Doubs: incompletion-optimal 56%, interception-optimal 10%; Fuller on Jefferson: 66% and 15%). Weakest validation of the entries read.
- Figures: 4 embedded images, 2 interactive animations hosted on GitHub Pages, plus a play button at the top.
- Length: short, estimated 900 to 1,100 words. Headings: Introduction, Methods, Results, Conclusion.
- Limitations admitted: out routes only; no ball tracking data; only informative when the defender can reach the ball; averages used for physical ability.

### A5. 2026: "Quantifying Pass Play Evolution Through Dynamic Completion Probability" (read in full)
- Author: Aditya M. Palepu. 2026, Broadcast Visualization Track, finalist.
- URL: https://www.kaggle.com/competitions/nfl-big-data-bowl-2026-analytics/writeups/new-writeup-1766008515218
- Idea: graph attention network (D4 symmetry) completion probabilities at the throw for every eligible receiver, and an LSTM tracking probability frame by frame during flight, so you can say a QB "threw a receiver open".
- Framing: opens on two quotes (Matt Stafford, Kurt Warner), then says existing Completion Probability 2.0 evaluates outcomes, not process.
- Design: a case study of Josh Allen to Gabe Davis, 44% at throw rising to 88% at catch; Warner's film comment is mapped to the model output.
- Validation: temporal split by week (train weeks 1 to 7, validate week 8, test week 9, 2022 to 2023 data); AUC 0.751 (throw) and 0.855 (flight); baselines (logistic 0.613, MLP 0.682, GNN without symmetry 0.720); ablations in an appendix file.
- Figures: 1 embedded image plus 2 iframes (animation); tables in text for the case study. Abstract at top.
- Length: estimated 1,200 to 1,500 words with a separate downloadable appendix (features, architecture diagrams, ablations, future work). Headings: Abstract, Introduction, Methods, Training and Results, Case Study, Applications and Future Work, Conclusion, References.
- Limitations: mostly given as future work; one play carries the story; no player-level stability test shown.

### A6. 2025: "Exposing Coverage Tells in the Presnap" (read in full)
- Authors: Smit Bajaj, Vishakh Sandwar (NYU). 2025, Undergraduate Track. Result: overall champions per a Sumer Sports post and an NFL Next Gen Stats article seen in search results; the Kaggle notebook itself does not state a placement.
- URL: https://www.kaggle.com/code/smitbajaj/exposing-coverage-tells-in-the-presnap
- Idea: a transformer predicts man or zone from any frame, so you can see which pre-snap movements give the coverage away; plus an interactive "digital whiteboard" where a user moves defenders and sees coverage odds change; plus team "tell sheets".
- Framing for a coach/QB: starts with Aaron Rodgers reading LB Alex Anzalone following a TE and checking to a man-beating concept (47-yard completion, most valuable play by EPA of 550 in their dataset), then Alex Smith describing Peyton Manning's pre-snap process. Then states two features.
- Metric design: frame-level transformer (4 layers, 2 heads), about 700k training frames from weeks 1 to 8, mirror augmentation; "tell" players found from probability swings of 10 points within half a second (about 3.5 times the median absolute deviation) and the largest mover in that window; team heatmaps for motion plays.
- Validation: week 9 held out; 89% man/zone accuracy pre-snap and 93% one second after the snap; benchmarked against the 95.4% Amazon and NFL model (with about 8 times more data); frame-to-frame stability shown on a play; leave-one-week-out for the tell analysis; manual random review of 10 plays to pick the tell rule; replicated real broadcast tweets (Shawn Syed, SumerSports) as test cases.
- Figures: author states 8 figures; mostly animations with hidden code cells, whiteboard screenshots and tell charts. Word count stated: 1992.
- Structure: I. Introduction, II. Model Architecture and Accuracy, III. A Digital Whiteboard, IV. Compiling Pre-Snap Tells, V. Conclusion, VI. Future Work, VII. Appendix (code link). References inline by author and year. Acknowledges industry mentors.
- Limitations admitted: sample size is small for team-level tells; motion heatmaps limited by sample; lower accuracy than the NFL model; model improvement left for more compute. Coverage labels are model labels, not human charting.

### A7. 2025: "CAMO: The Art of Pre-Snap Disguise" (skimmed)
- Authors: Nick Gurol, Shaan Chanchani, Ben Wolbransky, Tim Bryan. Notebook header says Metric Track. A press-release list seen in search placed it in the coaching track, so the track label differs by source. Finalist status is not confirmed by the NFL page I could read.
- URL: https://www.kaggle.com/code/brochillington/camo-the-art-of-pre-snap-disguise
- Idea and metric: CAMO (Coverage Assignment Misclassification Ownership): the share of a transformer's attention that each defender receives, summed over frames where the model misclassifies coverage, as a measure of who creates the disguise.
- Framing: "decoding defensive coverage assignments at a granular level is a challenge".
- Design: SumerSports-style transformer on 22 players, 6 features per player, 8 coverage classes, about 15k plays. Percent attention formula given.
- Validation seen: accuracy table (line set top-1 about 50% test; ball snap 61.3%; pass forward 73.9%; top-2 83% train and 78.7% test for line set to snap), and the argument that some misclassification is intentional disguise.
- What I could not read: the page text ended after the second animation example, so the CAMO values, team and player rankings, and conclusion were not rendered; I cannot describe them. Figures seen: two animated GIFs and two interactive play viewers.
- Notable: the notebook mixes visible code with outputs, which is the opposite of the clean-prose style of the winners.

### A8. 2024: "Uncovering Missed Tackle Opportunities" (read in full)
- Title: the Kaggle page title reads "Uncovering Missed Tackle Opportunities"; the first line inside the notebook reads "Uncovering Tackle Opportunities and Missed Opportunities".
- Authors: Matthew Chang, Katherine Dai, Daniel Jiang, Harvey Cheng. 2024, Metric Track. Result: winner per a search result; the nfl.com finalist article I read lists it as a finalist without saying which won (one Yahoo snippet in the same search named different people, which I could not reconcile, so treat as unconfirmed).
- URL: https://www.kaggle.com/code/matthewpchang/uncovering-missed-tackle-opportunities
- Idea and metrics: Tackle Probability (will defender X tackle within 1 second), Tackle Opportunity (probability above 75% for more than 0.5 seconds), Missed Tackle Opportunity (opportunity followed by a fall below 75% with nobody tackling), Tackle Opportunity Rate, Missed Opportunity Rate, Tackle Conversion Rate.
- Framing: starts with a Lombardi quote, then says made/missed tackle counts are only a surface view of a long process; names the new class of mistake ("not captured by current tackling metrics").
- Metric design: XGBoost on 9 features (distance, ball carrier speed, relative speeds, angle of attack, forward Voronoi area, team influence, blocker influence, pass or run), trained on 8,000 made and 1,583 missed tackles from weeks 1 to 8; the thresholds are tunable.
- Validation: held-out week 9 (836 made, 180 missed), AUC 0.93; five-fold CV; random-search tuning; SHAP summary for feature behaviour; two plays walked through frame by frame (Fournette, Drake 18-yard run where four defenders had missed opportunities but only one was charged with a missed tackle); position-group patterns match intuition (linebackers more opportunities, safeties and corners higher conversion); comparison table of players with similar tackles per play but different styles (Pitre vs Byard).
- Figures: Figures 1 to 7 plus Table 1 and 2, and appendix Figure A1 (SHAP). Mix of probability-over-time line with field animation, spatial-feature maps, ROC and confusion matrix, scatter plots by position, quadrant plots.
- Length and structure: author states Word Count 1994. Headings: Introduction (with metric definitions), I. Model, II. Illustrating Tackle Probability, III. Tackler Assessment, Conclusions, Acknowledgements (thanks Michael Lopez, Thompson Bliss), Appendix A model selection and B interpretation (SHAP). Code on GitHub.
- Limitations: model ties training labels to the frame of minimum separation for missed tackles (assumption stated); some overfitting acknowledged; no season-level repeatability test shown.

### A9. 2024: "Momentum-Based Fractional Tackles" (read in full)
- Authors: Quang Nguyen, Larry Jiang, Meg Ellingwood, Ron Yurko. 2024, Metric Track finalist (per nfl.com article).
- URL: https://www.kaggle.com/code/tindata/momentum-based-fractional-tackles
- Idea and metric: split credit for stopping a ball carrier's momentum among defenders in each contact window. Metric: momentum-based fractional tackles (MFT).
- Framing: tackles are not official stats; solo and assist are discrete and subjective; tackles should be judged by stopping forward progress.
- Design: model-free; contact window = frames with a defender within 1.5 yards (covers about 95% of first-contact and tackle distances); credit = fraction of peak momentum lost, split across frames and defenders; 5,539 run plays, 7,453 windows.
- Validation: strong positive correlation with tackles plus half assists; leaderboard consistent with tackle leaders; defensive linemen get more credit than their tackle counts suggest. One play worked through with arithmetic shown, including a defender with a missed tackle who still gets credit.
- Figures: several (distance histogram, window summaries, animation, scatter, leaderboard); I did not count them. Equations rendered inline.
- Length: estimated 1,500 to 1,800 words, not stated. Headings: Introduction, Data preprocessing, Identifying contact windows, Halting momentum and credit attribution, Analysis, Discussion, Appendix.
- Limitations admitted: window threshold is guessed from annotated first contact; no pose data so contact not observed; momentum recovery cases and temporal dependence left open; sum of credit does not have to equal one.

### A10. 2024: "Pull the Plug" (read in full)
- Authors: Ben Davis, Nidiyan Rajendran. 2024, Coaching Presentation Track finalist.
- URL: https://www.kaggle.com/code/bendavis71/pull-the-plug
- Idea: classify which edge-defender technique (Box, Spill, Dent) is used against Power, Counter and Trap runs, and recommend Spill against light boxes.
- Framing for a coach: starts with the league trend (lighter boxes, more pulling-lineman runs, NFL Live segment on record rushing), then a plain-language scheme primer with the three defensive options.
- Design: a layered pipeline built from tracking only (formation, front, pullers, blockers using a "vision cone", play type, technique); 879 gap plays across 27 play types, 588 relevant.
- Validation and evidence: EPA ridgeline plot and a table (success, explosive, stuff rates), then split by light vs heavy box; admits small samples.
- Figures: author states Image Count 7 and Dashboard Count 2; word count stated 1963. Includes a "visual glossary" of links for readers not familiar with the schemes.
- Structure: Introduction, Scheme Background, Methodology (layers), Analysis and Recommendations, Conclusions, Acknowledgements, Appendix, footnote definitions.
- Limitations: small sample sizes and space constraints, stated openly.

### A11. 2024: "SET: Spatial Edge Technique" (read in part; the last section was cut off)
Status: skimmed (about 12,000 of 13,350 characters read).
- Authors: Smit Bajaj, Viren Bhatia (NYU). 2024, Undergraduate Track finalist.
- URL: https://www.kaggle.com/code/smitbajaj/set-a-framework-to-evaluate-edge-setters
- Idea and metric: SET (Spatial Edge Technique) scores a defender on (1) overlap between his Voronoi region and the runner's projected location density 0.5 seconds ahead, and (2) outcome (tackle = 1, runner forced inside scaled by angle change over 90 degrees, lost edge = 0).
- Framing: a specific Lions vs Cowboys play where Aidan Hutchinson sets the edge and gets no stat credit; Bill Belichick and Robert Saleh quotes on why edges matter.
- Figures: 3 embedded images plus 5 YouTube animations of metric steps.
- Validation: week 7 only; binary success rate plus SET; admits one week is not season-long. No repeatability test.
- Limitations stated: one side of the ball; spill technique can mislabel the edge setter; tackle probability could be merged in.

### A12. 2023: "Between the Lines: How Do We Measure Pressure?" (read in full)
- Authors: Hassaan Inayatali, Daniel Hocevar, Aaron White (University of Toronto). 2023, overall champions (University of Toronto news items seen in search; the notebook does not state placement).
- URL: https://www.kaggle.com/code/hassaaninayatali/between-the-lines-how-do-we-measure-pressure
- I could not find an entry named STRAIN in any page I read, so I cannot confirm that name.
- Idea and metrics: Continuous Pocket Pressure (CPP), 0 to 100% every frame; Offensive and Defensive Pocket Life Expectancy (OPLE and DPLE) from survival analysis; Surplus Pressure (SP) for a defender, on versus off the field.
- Framing: counting sacks, hits and hurries describes results, not the pressure along the play, and cannot be attributed to units. Lists wider uses for CPP (QB evaluation, coverage, tempo).
- Metric design: player influence surface (building on Bornn and Fernandez 2018) with bivariate normal per player; angle scaling for linemen (blocker between QB and rusher); QB-distance scaling; QB-centred 6-yard distribution; raw pressure normalised so 0.8 means collapsed pocket.
- Validation: completion percentage falls monotonically by CPP bucket; 83% of recorded pressures sit at CPP of 0.8 or higher, showing the existing pressure stat misses the middle; three plays shown at different pressure levels; Kaplan-Meier with censoring; DPLE re-run on four-man rushes only to check scheme confounds; rankings plot of OPLE vs DPLE by team.
- Figures: several (plots of CPP over time, buckets, Kaplan-Meier, quadrant plot, SP rankings); not counted. Plain bold headings, "How is this innovative and useful to the NFL?" box near the end (this question appears in the 2022 winner too, so it was likely a template given by the host).
- Length: not stated; estimated 1,500 to 1,800 words. Links to code, dataset, figures and formulas at the end.
- Limitations: filtered to shotgun and empty (80% of data), removed QB scrambles and penalties, 4,911 plays; SP depends on roster substitution and coaching choices; limited data forces lower censor time.

### A13. 2022: "Punt Returns: Using the Math to Find the Path" (read in full)
- Authors: Robyn Ritchie, Brendan Kumagai, Ryker Moreau, Elijah Cavan (Simon Fraser University). 2022, grand champion (NFL video page and Posit snippet in search).
- URL: https://www.kaggle.com/code/robynritchie/punt-returns-using-the-math-to-find-the-path
- Idea and metrics: an algorithm for the returner's optimal path at every frame (Delaunay "windows", penalised expected arrival time, A-star search), with Frechet Path Deviation as decision-making score; Return Yards Above Expected (RYAE) from a conditional density model; Adaptive Stochastic Convex Hull for field control.
- Framing: a returner decides in a split second; "we determine the best punt returners by evaluating performance". One running example play (Jamal Agnew, 74-yard TD) is used all the way through.
- Validation: trained 2018 to 2019, tested 2020; correlation -0.44 between log yards and path deviation; MAE by return length (about 2, 5, 15 yards for 0 to 10, 10 to 20, 20 to 30 yard returns); admits the model does worst on long returns; rankings of 2020 returners with at least 10 returns.
- Figures: path map for the example play, deviation vs yards scatter, conditional density animation, rankings table; not counted. Code hidden in cells.
- Length: author states Word Count: 1923. Headings: Introduction, Data Preparation, Part I Find the Best Path, Part II Evaluate Plays, Rankings, "How is this innovative and useful to the NFL?", Links.
- Other 2022 finalists listed in a search snippet of the NFL video gallery (not read): "Optimal Run Path For Kick Returners", "Augmented Reality for Kickoffs and Punts", "FireTime: Evaluating Gunners and Vises", "Where Should Punters Aim?", "Evaluating Punters Relative to Optimal Punting".
- Winners' own tips (r-bloggers article, read): scope early, parallelise code, polished ggplot2 and gganimate visuals, Shiny app, share code.

### A14. 2021: "A Framework for Accessing Individual Defensive Performance in Coverage" (read in full)
- Kaggle URL slug and Kaggle listing read "A Defensive Player Coverage Evaluation Framework"; the page's own title reads "A Framework for Accessing Individual Defensive Performance in Coverage" (the word "Accessing" is as printed).
- Authors: Wei Peng, Marc Richards, Sam Walczak, Jack Werner. 2021 (2020 to 21 season, 2018 tracking data), winner (search snippet from NFL and Pitt pages).
- URL: https://www.kaggle.com/code/model284/a-defensive-player-coverage-evaluation-framework
- Idea and metrics: classify each defender as man or zone (K-Means), assign who he is covering (IO-HMM for zone), then score before and after the pass: DPOE (Defended Passes Over Expectation), CPA, EPAA/P after the pass; SEP, ECPA/P, xEPAA/P before the pass.
- Framing: current coverage stats only count plays where the defender's man is targeted and the nearest-defender assumption is shaky.
- Validation: reports correlations of pre-pass metrics with outcomes (SEP about 0.12, ECPA about 0.37, xEPAA/P about 0.36); five-fold CV for XGBoost; face-validity lists of top man and zone defenders (Gilmore, Humphrey, and others); admits man/zone labels are uncertain.
- Figures: 5 figures and 2 results tables, plus matrices of estimated parameters. Word count not stated; estimated 1,800 to 2,000. Headings numbered 1 to 5 with appendix pointing to GitHub.
- Limitations: coverage type identification, assignment quality; hopes real coverage labels could be used.

### A15. 2022 other, 2023 other (only titles seen)
- 2023: "xPassRush: Identifying Pass Rushers Pre-Snap" appears on an author's personal site as a 2023 finalist (only abstract seen via search snippet). Full 2023 finalist and honorable mention list not obtained.

---

## Part B. Entries and sources I could not read

Could not read:
- operations.nfl.com finalist and recap pages (the "2023-big-data-bowl-finalists", "2025-big-data-bowl-finalists", "finalists-named-in-5th-annual-nfl-big-data-bowl", "nfl-announces-the-finalists-for-the-seventh-annual-big-data-bowl", "2022-big-data-bowl-video-gallery" and 2024 winner pages): all returned HTTP 404 or a stopped-web-app 403 through WebFetch and the browser. The list of 2025 finalists below is from the search snippet only.
- 2025 other finalists seen only in a search snippet: "Motion for More" (Luke Neuendorf), "Decoding Audibles" (Guy and Roee Haiby), "Cat and Mouse: Motion vs. Defensive Alignment" (S. Shah). Not read.
- 2024 other finalist: "No Edge, No Chance" (Shane Hauck, Marion Haney, Devin Basley, Vinay Maruri) URL https://www.kaggle.com/code/devinbasley26/no-edge-no-chance (only listing seen).
- 2023 full finalist list and the other finalists' notebooks; 2022 and 2021 other finalists' notebooks.
- 2019 (first Big Data Bowl, papers) and 2020 (rushing yards prediction): not read. I only saw search-snippet mentions (the 2020 "Zoo" Kaggle solution informed the NFL and Amazon coverage classifier).
- The AWS Builder tips page was readable through WebFetch only as a summary.
- The 2026 Kaggle winners page listed five finalists; all five were read. I did not look for honorable mentions.

---

## Part C. What winners do (patterns to copy)

1. Open with one named play, not with a literature review. The 2025 winner opens on Aaron Rodgers reading Anzalone; the 2026 winner on Burrow, Higgins and Delpit; the 2026 contested space entry on a Giants and Eagles play with Wan'Dale Robinson; Path Against The Pass on the Bland interception. Each play is then reused as the running example (Agnew in the 2022 winner, Hutchinson in SET).

2. Name the stat that is missing and say why it fails, in one or two sentences. "Made and missed tackle counts offer only a surface-level understanding" (2024 winner); sacks, hits and hurries "provide little information" about pressure through the play (2023 winner); coverage stats only count targeted plays (2021 winner); outcomes are noisy so measure the process (Ghostbusters).

3. Give the metric a short memorable name and a plain definition list early. Examples: Tackle Opportunity, Missed Tackle Opportunity, Converted Opportunity (2024 winner, with threshold 75% for 0.5 seconds); CPP, OPLE, DPLE, SP (2023); SLIME and ECTOPLASM (2026 winner, themed on the prompt); CAMO; SET; DPOE. Several entries wrote the definition as a bullet list right after the introduction.

4. Decompose a familiar number into parts a coach can act on. 2024 winner splits tackles per play into opportunity rate and conversion rate (Pitre vs Byard example); Ghostbusters splits positioning from catch-point skill and shows that positioning carries almost all the persistent skill.

5. Show a probability or score moving through a play. Frame-by-frame lines with a field animation (2024 winner Figures 4 and 5; Path Against The Pass; Palepu; CPP in 2023; the 2022 winner conditional density). It lets a viewer see the exact moment things changed.

6. Validate with held-out data and a simple baseline. Hold out the last week (2024 winner week 9, 2025 winner week 9, Palepu week 9); leave-one-week-out (Ghostbusters); train 2018 to 2019, test 2020 (2022 winner). Compare to a plain baseline (Palepu logistic and MLP; Path Against The Pass against nflfastR).

7. Show face validity by naming players whose reputations are known. Ghostbusters names Bland and Johnson (All-Pro) at the top and run-stopping linebackers at the bottom; 2021 winner lists Gilmore, Humphrey and Sherman; MFT leaderboard matches the tackle leaders. Judges from clubs can check these in seconds.

8. Compare against the existing stat and say where they disagree. MFT versus tackles plus half assists (high correlation, but DL get more credit); CPP shows 83% of recorded pressures sit at CPP of 0.8 or higher; Drake play where only one of four defenders is charged with a missed tackle.

9. Be honest about noise. Ghostbusters reports that most variance is noise (ICC under 2%) and then shows the part that persists. This is the clearest example in the set of a repeatability argument made in one table.

10. Pair the analytical result with a tool or visual a coach could use. The 2025 winner's interactive whiteboard and tell sheets; Pull the Plug dashboards; Decision Point and Palepu broadcast graphics; the 2022 winner's optimal-path overlay and Shiny app (per its authors' tips article).

11. Anchor to a real football statement from a coach or analyst. Belichick on edges (SET), Kurt Warner on throwing a receiver open (Palepu), Alex Smith on Manning (2025 winner), Saleh's "stop sign". It signals football literacy to club analysts.

12. Credit prior work in the text and build on it visibly. Ghostbusters builds on NFL Ghosts (Yurko); Path Against The Pass thanks SumerSports and last year's winners; 2025 winner credits SumerSports, Song et al. and Amazon; SET cites Bornn and Fernandez 2018 and the 2023 winners. References stayed short and inline (author and year), not a long bibliography.

13. Stay inside the word cap on purpose. Authors stated 1,994 (2024 winner), 1,992 (2025 winner), 1,963 (Pull the Plug) and 1,923 (2022 winner) words; the winners used almost the full allowance with hidden code cells and appendices for model detail (2024 winner appendix A and B on model selection and SHAP; Palepu a downloadable appendix). For 2027 the user says the cap is 2,000 words and fewer than 10 figures or tables, so plan the appendix as a link, not as extra text.

14. Count figures and state it. The 2025 winner printed "Final figure count: 8"; Pull the Plug printed "Image Count = 7, Dashboard Count = 2". Both put the number on the page so a judge sees compliance.

15. End with limitations that are specific and short, and a "why it matters to a team" line. Ghostbusters: closest defender only, single end moment. MFT: contact window guessed from first contact. 2023 and 2022 winners used a "How is this innovative and useful to the NFL?" block. Decision Point: out routes only, no ball tracking.

Patterns seen in weaker or less-decisive entries (for contrast): The Decision Point has no validation beyond two plays; CAMO is code-heavy and its results were not visible in the rendered notebook; Palepu relies on one case study.

---

## Part D. What judges said

I could not find any published scoring rubric or recap commentary from Michael Lopez or Tom Bliss. What I found, all secondhand:

- A search summary of an AWS Builder page ("Learn, build and launch with AWS for the NFL Big Data Bowl 2026", https://builder.aws.com/content/2oAsAXNgbmcR3gXCCTANimEePA7/learn-build-and-launch-with-aws-for-the-nfl-big-data-bowl-2026) lists submission tips attributed to the NFL's Andrew Patton. Paraphrased: stay on topic and answer the year's prompt; acknowledge what the work cannot show and do not overstate given narrow data and short time; make it easy to read because graders review in spare time; write concisely and avoid flowery writing; give the write-up as much care as the technical work because weak explanations are easy to spot; proofread; pick a clear, memorable and informative title; size visuals so charts and legends are readable; use polished colours; use correct football terminology because obvious errors undermine credibility with expert graders. The AWS Builder page itself was read as a fetched summary, not the raw page, so wording may be off.
- The nfl.com article for the sixth annual finalists contains quotes from Michael Lopez (the Big Data Bowl "continues to spearhead innovation in football analytics") and AWS's Julie Souza, but no judging commentary.
- A search snippet from NFL pages says analytics-track entries are judged by data analysts from NFL teams, and that earlier judging panels included Cynthia Frelund, former participants, AWS data scientists and NFL linebacker Najee Goode (snippet only, not read in full). Another snippet says finalists present at the NFL Scouting Combine, and that winning ideas have influenced Next Gen Stats (expected rushing yards, route recognition, coverage classification).
- A snippet from an NFL page said that the narrower the focus, the better the submission (I did not see the page itself).
- The 2022 winners' tips article (r-bloggers, https://www.r-bloggers.com/2022/10/tips-for-getting-started-with-the-nfl-big-data-bowl-from-the-2022-winners/) says nothing about what judges valued, but gives winner-side advice (scope early, parallelise, visualise intuitively, share code).
- Not found: Football Ops recap commentary on individual entries, podcast quotes, or tweets about judging.

---

## Reference list

2026
- Lucca Ferraz. "Ghostbusters: Back off man, I'm a Data Scientist!" 2026 (competition run in 2025), University Track, Grand Prize. https://www.kaggle.com/competitions/nfl-big-data-bowl-2026-analytics/writeups/ghostbusters-back-off-man-im-a-data-scientist
- Ameya Velankar. "Visualizing Contested Space to Optimize Defensive Outcomes After the Pass." 2026. https://www.kaggle.com/competitions/nfl-big-data-bowl-2026-analytics/writeups/new-writeup-1763346815984
- Jack Sullivan, Shekhar Shah. "Path Against The Pass." 2026. https://www.kaggle.com/competitions/nfl-big-data-bowl-2026-analytics/writeups/new-writeup-1765813974702
- Connor Thompson, Grant Nielson, Evan Miller, Evan West. "The Decision Point." 2026. https://www.kaggle.com/competitions/nfl-big-data-bowl-2026-analytics/writeups/the-decision-point
- Aditya M. Palepu. "Quantifying Pass Play Evolution Through Dynamic Completion Probability." 2026. https://www.kaggle.com/competitions/nfl-big-data-bowl-2026-analytics/writeups/new-writeup-1766008515218
- 2026 winners list: https://www.kaggle.com/competitions/nfl-big-data-bowl-2026-analytics/hackathon-winners

2025
- Smit Bajaj, Vishakh Sandwar. "Exposing Coverage Tells in the Presnap." 2025. https://www.kaggle.com/code/smitbajaj/exposing-coverage-tells-in-the-presnap
- Nick Gurol, Shaan Chanchani, Ben Wolbransky, Tim Bryan. "CAMO: The Art of Pre-Snap Disguise." 2025. https://www.kaggle.com/code/brochillington/camo-the-art-of-pre-snap-disguise

2024
- Matthew Chang, Katherine Dai, Daniel Jiang, Harvey Cheng. "Uncovering Missed Tackle Opportunities." 2024. https://www.kaggle.com/code/matthewpchang/uncovering-missed-tackle-opportunities
- Quang Nguyen, Larry Jiang, Meg Ellingwood, Ron Yurko. "Momentum-Based Fractional Tackles." 2024. https://www.kaggle.com/code/tindata/momentum-based-fractional-tackles
- Ben Davis, Nidiyan Rajendran. "Pull the Plug." 2024. https://www.kaggle.com/code/bendavis71/pull-the-plug
- Smit Bajaj, Viren Bhatia. "SET: Spatial Edge Technique, A Framework to Evaluate Edge Setters." 2024. https://www.kaggle.com/code/smitbajaj/set-a-framework-to-evaluate-edge-setters
- NFL.com finalists article, sixth annual Big Data Bowl: https://www.nfl.com/news/nfl-announces-finalists-for-sixth-annual-big-data-bowl

2023
- Hassaan Inayatali, Daniel Hocevar, Aaron White. "Between the Lines: How Do We Measure Pressure?" 2023. https://www.kaggle.com/code/hassaaninayatali/between-the-lines-how-do-we-measure-pressure

2022
- Robyn Ritchie, Brendan Kumagai, Ryker Moreau, Elijah Cavan. "Punt Returns: Using the Math to Find the Path." 2022. https://www.kaggle.com/code/robynritchie/punt-returns-using-the-math-to-find-the-path
- Tips from the 2022 winners: https://www.r-bloggers.com/2022/10/tips-for-getting-started-with-the-nfl-big-data-bowl-from-the-2022-winners/

2021
- Wei Peng, Marc Richards, Sam Walczak, Jack Werner. "A Defensive Player Coverage Evaluation Framework" (page title: "A Framework for Accessing Individual Defensive Performance in Coverage"). 2021. https://www.kaggle.com/code/model284/a-defensive-player-coverage-evaluation-framework

Other pages used
- AWS Builder, NFL Big Data Bowl 2026 tips: https://builder.aws.com/content/2oAsAXNgbmcR3gXCCTANimEePA7/learn-build-and-launch-with-aws-for-the-nfl-big-data-bowl-2026
- University of Toronto Sports Analytics (2023 champions): https://sportsanalytics.sa.utoronto.ca/?p=746
- Operations Football Ops Big Data Bowl landing page (links to the 2026 winners page): https://operations.nfl.com/gameday/analytics/big-data-bowl
