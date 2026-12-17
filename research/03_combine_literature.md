# 03. Combine literature notes (prior work for NFL Big Data Bowl 2027 entry)

Compiled 2026-12-17. Labels: V = verified (saw PubMed abstract, publisher or repository record, or paper text); U = unverified (secondary source, search snippet or memory). Numbers are copied from abstracts unless marked. Reference numbers in square brackets point to the list at the end.

Bottom line first: the published literature uses the official Combine results (times, jumps, reps), not the 10 Hz tracking recorded during the drills. I found no peer reviewed paper that uses Combine tracking data. The only public use is NFL Next Gen Stats / Combine IQ (top speed, 10 yard split, speed at 10 yards, acceleration) and journalism built on it.

---

## 1. Combine drills versus NFL performance

**Kuzmits and Adams 2008 [1] (V).** QB, RB, WR drafted 1999 to 2004. Combine tests (dashes, bench, jumps, shuttles, 3-cone, Wonderlic) against draft order, three years of salary and games played, and position data. Result: no consistent relation with pro performance, except sprint tests for RBs. Open: only three skill positions, outcomes mix salary with games played (both depend on draft slot), no tracking.

**Sierer et al. 2008 [2] (V).** 321 players, 2004 and 2005 Combines. Drafted versus undrafted differed for skill players in 40 (P<0.001), vertical (P=0.003), pro-agility (P<0.001), 3-cone (P<0.001); linemen differed in 40, bench and 3-cone. Open: this is about draft status, not performance.

**Robbins 2010 [3] (V).** 1,155 players invited and drafted 2005 to 2009, 17 positions, 8 tests. Normalising (by position) gave no advantage in predicting draft order; sprint time and jumping carried most weight with decision makers. Robbins 2011 [4] (V) and 2012 [5] (V) are companions. In 2012, 9.1, 18.3 and 36.6 m times correlate r = 0.900 to 0.967 (n = 1,136); 18.3 m shuttle and 3-cone r = 0.948; COD correlations with sprint and jump are weaker (r from 0.250 to -0.653). Robbins suggests a moving-start max-speed test would add independent information. Relevant to us: the drills overlap heavily in their summary times, which is the argument for within-drill phase variables.

**Lyons, Hoffman, Michel and Williams 2011 [6] (V for citation and abstract; numbers not seen).** 764 players drafted 2002 to 2004 per secondary sources (U). Collegiate performance predicted NFL performance better than Combine physical tests, and its validity declined over four years (simplex pattern). Open: effect sizes not read.

**Berri and Simmons 2011 [7] (V for abstract).** Quarterbacks. Weak link between draft-day evaluation and later performance; many factors that raise draft position do not predict NFL performance. Wolfson, Addona and Schmicker 2011 [8] (V for citation; abstract via search snippet): QBs drafted since 1997, outcomes games played and Net Points; college stats had little value, remaining error treated as largely noise. Open: neither isolates athleticism.

**Mulholland and Jensen 2014 [9] (V).** Tight ends. Regression and recursive partitioning on draft order and career success; the measures that predict draft order are not the same as those that predict career success. Open: I did not see numbers. A 2019 follow-up (Chance, wide receivers and tight ends, [10], U) exists; I could not confirm authors, year or details, so do not cite it without checking.

**Pitts and Evans [11] (V for citation).** Applied Economics 2018, 50(27), 2957 to 2966. Wonderlic score positively related to QB performance (QBs drafted 2002 to 2012, per the abstract and a blog write-up). First names not confirmed. Cognitive, not physical.

**Teramoto, Cross and Willick 2016 [12] (V).** 276 RBs and 447 WRs, Combines 2000 to 2009, first three years and career. After adjusting for games played, draft position, height, weight: 10 yard split best predicted RB yards per attempt (p=0.002 first 3 years, p<0.001 career); WR vertical jump related to yards per reception (p=0.001, p=0.004). Conclusion: some predictive value. Open: only the 10 yard split enters from the 40, no within-drill structure; WR outcome is a rate stat that depends on role.

**Park 2016 [13] (V, undergraduate report, not peer reviewed).** QB, WR, RB Combines 2000 to 2010; regression, random forest; faster WR and RB more likely drafted, QBs perform independently of Combine measures. Citable only as a thesis.

**Hedlund 2018 [14] (V).** 5,506 players, 2002 to 2016. Compared later All-Pro and Pro Bowl players with others by position. Elite players were faster in the 40 at every position, taller or heavier at most; direction for shuttle and 3-cone varied by position (e.g. elite QB, RB, TE slower in shuttle and 3-cone; elite OL and LB faster in both). Open: elite honours are rare and depend on playing time and draft slot.

**Vincent, Blissmer and Hatfield 2019 [15] (V).** 2005 to 2010 Combine attendees who played in the NFL: QB 44, RB 82, WR 116, LB 139, DE 59, DT 72. Hierarchical regression, first three seasons (four for QB). Combine variables explained 4% to 62% of variance in individual on-field variables (QB rushing yards 62.2%; RB total rushing yards r2=0.200). Authors call the tests "modest predictors" and suggest adding power measures. Open: small n per position, many outcomes tested.

**Cook, Ryan, Snarr and Rossi 2020 [16] (V).** 1,537 participants 2013 to 2017, six normalised athletic measures, next-year game performance. Of 35 correlations only 2 moderate (r = 0.320 and 0.332), the rest below 0.3; vertical jump, bench and PRO explained about 2.6% of variance. Conclusion: little predictive ability.

**Frank, King, Dennard and Macnamara 2023 [17] (V).** 20 years of Combine data, discriminant function analysis, outcomes draft status, games played and started, honours. Offensive positions: single measures were often best; defensive positions: significant combinations of traits. Open: still only official drill summaries.

**Rishis, Johnston and Baker 2023 [18] (V).** PRISMA systematic review, 1,954 articles screened, 68 retained linking Combine data to future success. Results mixed; calls for work on long-term influence. Best single entry point for the "mixed evidence" statement.

**Szekely, Sinnott, Halow and Ryan 2023 [19] (V, arXiv preprint).** Six ML algorithms; predicting at least one NFL snap 83% accuracy; career snaps for drafted players poor (RMSE 1,210 snaps, R2 = 0.17).

**LaPlaca and McCullick 2025 [20] (V for abstract; the date you gave, 2020, appears to be wrong).** Res Q Exerc Sport 96:545 to 554. Players averaging 10+ games a season versus fewer: every position group had at least one test that differed significantly; e.g. QB n=206, RB n=314, WR n=501.

**Doyle, Stanelle, Riechman and Mann 2027 (epub Aug 2026) [21] (V).** 3,681 players. Four components: momentum (26.5 to 36.1% of variance), power (22.1 to 29.5%), change of direction (15.5 to 19.7%), strength (10.0 to 11.5%). Few components predicted draft probability (skill players only), AUC under 0.75. Conclusion: Combine explains within-position physical variance but is a poor predictor of draft outcome. Most recent and closest in spirit to a "latent factor" framing.

**Agar-Newman, MacRae, Tsai and Klimstra 2024 [22] (V).** 4,149 athletes 1999 to 2020. Vertical jump, broad jump, height and mass predict 9.14 m (adj R2=0.76, SEE 0.05 s), 36.58 m (0.84, 0.12 s) times. Relevant to us: shows that official split times are largely predictable from jumps and size, so residual (what tracking adds) is the interesting part.

**Other public models.**
- Sumer Sports, Bruchhaus and Kerr, Feb 2026 [23] (V). 2008 to 2022 draft classes, three-season averages of counting stats; soft threshold r = 0.30. Almost no drill reaches 0.30 for QB, RB, WR; TE 40 near 0.35; inside LB and CB speed tests above 0.30; safeties below 0.25. They also use "estimated (tracking-based) tests" for 2019 to 2022 classes; as far as I can tell these are estimates from college tracking, not Combine tracking, and they suggest gauntlet tracking speed might be more useful than the 40 for WR (the article's suggestion, not a result). I could not find a "Meil" or "Dhar" author for combine-by-position work (U, not found).
- PFF [24] (V for snippets). Five-season RB study: sub-4.40 backs 4.6 yards per carry vs 4.4 for 4.40 to 4.49. WR: passer rating when targeted 92.3 (sub 4.40), 94.4 (4.40 to 4.49), 97.2 (4.50 to 4.59), 96.9 (4.60+). Not peer reviewed.
- FiveThirtyEight [25] (V for snippet). 40 time versus career receiving yards per route run, no association; flagged selection and survivorship bias.
- Relative Athletic Score (Kent Lee Platte) [26] (V for description): each measure ranked as a percentile against historical players at the position and scaled to 0 to 10; overall score is an average. No published validation that I found.
- Speed Score [27] (V for formula, U for origin): SS = 200 x weight / 40 time^4. Attribution (I believe Football Outsiders, Bill Barnwell) not confirmed. Dynasty League Football critique of its theory [27].
- SackSEER (Nate Forster, Football Outsiders, 2010) [28] (U, Wikipedia mirror). Reported inputs: vertical jump, short shuttle, adjusted college sack rate, games missed. I could not retrieve the original chapter. Football Outsiders' "Explosion Index" and "Playmaker Score": not found, not verified.
- NFL Next Gen Stats Draft Model, NGS Analytics Team, about Feb 2020 [29] (V). Position-specific XGBoost, target probability of becoming a starter or Pro Bowler in first three seasons; inputs Combine drills (since 2003), college stats (since 2005), size; monotonic constraints; scores on 50 to 99 scale for athleticism, production, size, overall. Validation shown is anecdotal (13 of 13 players with score 92 or more started at least four games as rookies in 2019). No formula for the athleticism composite. I found no Mike Band authorship in what I read (U). Combine IQ (2025 launch, AP) [30] (U, page blocked): adds tracking-based drill metrics.

What items in section 1 leave open: every study uses one number per drill (or an official split). None asks how the player produced the time.

---

## 2. Sprint mechanics and 10 Hz acceleration profiling

**Samozino et al. [31] (V for abstract via search; page numbers not confirmed).** Scand J Med Sci Sports, DOI 10.1111/sms.12490 (online 2015, volume year 2016). Field method for force-velocity-power profiles from split times or velocity-time data, validated against force plates in 9 sprinters. Model: v(t) = vmax (1 - exp(-t/tau)); a(t) = (vmax/tau) exp(-t/tau); horizontal force = m a + air friction. Validity requires the athlete to approach vmax; one source reports fitting errors suggest a second-order exponential rather than first order [32] (the R `shorts` package page, secondary). Open: not tested on 40 yard data from tracking.

**Clark, Rieger, Bruno and Stearne 2019 [33] (V).** The task brief said Weyand as author; the PubMed record lists Clark KP, Rieger RH, Bruno RF, Stearne DJ, JSCR 33(6):1542 to 1550, DOI 10.1519/JSC.0000000000002081. 2016 Combine, public body mass and splits at 9.1, 18.3, 36.6 m. Vmax correlated with time at 9.1 m (r2 = 0.72), 18.3 m (0.83), 36.6 m (0.94). Fast and slow groups accelerated with similar tau (0.768 +/- 0.068 vs 0.773 +/- 0.070 s). Conclusion: max velocity is what separates 40 times. Open: they had only three split times per athlete (no continuous curve) and the 2016 Combine; so tau and vmax were estimated from three points. A 10 Hz trace gives 40 to 50 points.

**Brechue, Mayhew and Piper 2010 [34] (V for abstract).** 61 college football players, 9.1, 36.6, 54.9 m with 9.1 m intervals. Power correlates with 9.1 m acceleration and velocity r about 0.73 to 0.82; relative strength matters more than absolute. Sprint performance set by rapid acceleration to about 18.3 m then high velocity. Open: interval resolution is 9.1 m.

**Nagahara [35] (U).** Nagahara, Naito, Morin and Zushi 2014, Int J Sports Med 35(9):755 to 761, "Association of acceleration with spatiotemporal variables in maximal sprinting" (found by search snippet). King, Burnie, Nagahara and Bezodis (J Sports Sci 2022 or 2023) report athletes reach about 70% of maximum velocity by the end of step four (snippet). Not read in full.

**10 Hz tracking validity.**
- Varley, Fairweather and Aughey 2012 [36] (V). J Sports Sci 30(2):121 to 127. 3 participants, 80 trials; 10 Hz GPS two to three times more accurate than 5 Hz (CV 3.1 to 11.3%), up to six times more reliable (CV 1.9 to 6.0%) for instantaneous velocity during acceleration, deceleration and constant motion. Open: GPS not RFID; 3 participants.
- Buchheit et al. 2014 [37] (V). Int J Sports Physiol Perform 9(3):442 to 445. 50 identical units; between-unit variation from 1% (max speed) to 56% (number of decelerations above 4 m/s2). Acceleration and deceleration counts are the least trustworthy GPS outputs.
- Delaney, Cummins, Thornton and Duthie [38] (V for title and DOI from repository). "Importance, reliability and usefulness of acceleration measures in team sports", JSCR 32(12):3485 to 3493 (2018 print; repository lists 2017), DOI 10.1519/JSC.0000000000001849. I did not read the results.
- Harper, Carling and Kiely 2019 [39] (V). Sports Med 49:1923 to 1947. 19 studies, seven team sports; GPS above 5 Hz; high (above 2.5 m/s2) and very high (above 3.5 m/s2) efforts; decelerations generally outnumber accelerations except in American football; 40% of studies at high risk of bias in data collection.
- Harper et al. 2022 [40] (V, narrative review, not systematic). Sports Med 52(10):2321 to 2354. Intense decelerations below -3 m/s2; braking peaks in first about 50 ms of stance with forces up to 2.7 times first-step acceleration forces; early deceleration phase = peak velocity to 50% of peak, late = 50% to minimum.
- Wellman et al. [41] (V) quantify game demands (below).
- RFID/UWB specifics: I found no peer reviewed validity study of Zebra's RFID system for acceleration or deceleration (U, not found). Treat NFL tracking noise characteristics as unknown to the literature; any differentiation of 10 Hz position to get acceleration needs smoothing (general knowledge, not from a cited study here). Check the BDB data description for the vendor smoothing applied to the `s`, `a` columns.

---

## 3. Change of direction

**Nimphius, Callaghan, Spiteri and Lockie 2016 [42] (V).** JSCR 30(11):3024 to 3032, DOI 10.1519/JSC.0000000000001421. COD deficit = 505 time minus 10 m sprint time. 17 cricketers: deficit r = 0.74 to 0.81 with 505 time, r = -0.11 to 0.10 with sprint time; raw 505 time correlated with sprint time r = 0.52 to 0.70; 5 of 17 classified differently. Open: n=17, a single 180 degree test. Its logic extends naturally to 3-cone and shuttle (time minus linear time over the same distance).

**Harper et al. 2022 [40].** Deceleration is the limiting step in COD; see above.

**Dos'Santos and colleagues (U).** Reported (via snippet) that faster athletes have longer COD deficits and published on COD deficit asymmetry; exact references not verified. Do not cite without looking up.

**Curvilinear sprinting.** Loturco et al. 2020 [43] (V for snippet): 28 under-20 soccer players, 17 m linear and curve sprint; curve deficit = linear 17 m velocity minus curve velocity; large to very large relation between linear speed and curve speed. Fílter et al. 2021 [44] (V for snippet): 33 players, about 70% showed opposing directional dominance (e.g. curve left, COD right). Freitas et al. 2020 and Kobal et al. 2021 [45] (U, snippet only). Small samples (17 to 33), soccer not football.

**3-cone and pro-agility reliability.** A JSCR 2016 paper on NCAA D-I football players (n = 64) [46] (U: title "Relationship Between Agility Tests and Short Sprints" from a repository record, authors not captured): ICC 3-cone 0.962, 10 yd sprint 0.974, I-test 0.914; CV 1.2%, 1.2%, 1.9%; smallest worthwhile difference 6.6% for I-test, 3.7% for 3-cone. These are test-retest numbers for hand or gate timing across weeks; they do not tell you rep-to-rep consistency within a day.

**Phase and split measures proposed.** Deficit measures (above); early versus late deceleration phase [40]; Robbins suggests moving-start tests [5]. I did not find a published phase decomposition of 3-cone or 5-10-5 (plant, turn, re-acceleration) using Combine data.

---

## 4. In-game tracking outcomes and game speed

**Next Gen Stats metrics** (separation, get-off, pressure probability, expected YAC): defined on nfl.com/nextgenstats; I did not fetch the definitions pages (U). Top speed leaderboards: Tyreek Hill 23.24 mph on a returned kick (fastest logged), DK Metcalf 22.23 mph in 2023, KaVontae Turpin 22.36 mph in 2024 (news summaries [47], U for exact values, from Fox and similar).

**Wellman, Coad, Goulet and McLellan 2016 [41] (V).** JSCR 30(1):11 to 19, DOI 10.1519/JSC.0000000000001206. 33 NCAA D-I FBS players, 12 games in 2014, 295 data sets, GPS with accelerometers. WR and DB higher total distance, high-intensity running and sprint distance than other groups (p<=0.05). Wellman 2017 on accelerometer impacts (n = 294 data sets) [48] (U, snippet).

**Combine speed versus game speed.**
- InsideHook, Bleier, 15 Jan 2021 [49] (V). Metcalf 4.33 40 at 2019 Combine, chased down Budda Baker (4.45 40) at 22.64 mph over 114.8 yards; Baker 21.27 mph. One play, anecdote.
- Pro Football Talk, Michael David Smith, 4 Mar 2024 [50] (V). Players wear chips; Puka Nacua (2023) ran a 4.57 40 but 20.06 mph in the gauntlet, fastest WR; Keon Coleman (2024) ran 4.61 but 20.36 mph in the gauntlet, 21.71 mph on the go route. Argues tracking tipped teams off that Nacua played faster than he ran. This is the claim an entry could test systematically.
- A secondary summary [47] quotes a "no correlation between 40 time and play speed" statement for a handful of players (e.g. Howard 4.59 and Ginn 4.28 both about 22 mph); this is an informal comparison (U), not a study.
- Reel Analytics, Tracking Football, Telemetry Sports: I did not find primary pieces linking Combine to in-game speed (U, not found). Treat as open.

---

## 5. Prior use of Combine tracking data

- Zebra blog on the 2022 Combine [51] (V, promotional). First time several metrics were captured via RFID at the Combine: how players changed direction, accelerated, decelerated. Tags on shoulder pads (about nickel sized). Zebra is the official NFL on-field tracking provider. Whether earlier years had tracking: not confirmed.
- NGS Combine tracking posts (nfl.com videos and photo essays [52], U): top speed at 10 yards of the 40, top speed in the 40, gauntlet speeds. Examples in secondary coverage: 2025 Isaiah Bond top speed 24.17 mph (U), 2026 reports compare Brenen Thompson's 4.26 with Xavier Worthy's 23.62 mph (U).
- Combine IQ (NFL Next Gen Stats, launched 2025 per AP coverage [30], U): ranks on top speed, 10 yard split, speed at 10 yards, acceleration; also Draft IQ.
- NGS Draft Model [29] feeds Combine results into athleticism scores; whether tracking-derived metrics enter the model is not stated.
- Peer reviewed: nothing found. Sloan Sports Analytics Conference: I searched but found no paper on prospect evaluation with Combine tracking (U, not found). Sumer Sports [23] uses tracking-based estimates from college, not Combine tracking.

---

## 6. Methodological cautions (applies to any entry)

These are standard statistical points; where a source in this file supports one, it is cited.

1. Selection and range restriction. Only invited players test; only drafted or signed players have NFL outcomes. Combine measures correlate weakly with outcomes partly because of range restriction. FiveThirtyEight flagged survivorship bias [25]; Doyle et al. [21] show undrafted players sometimes out-test drafted ones.
2. Draft capital as collider or confounder. Draft slot is influenced by Combine results and strongly influences playing time, so adjusting for it (as Teramoto [12] does) can bias or absorb athleticism effects; not adjusting lets athleticism proxy for draft slot. Choose the estimand explicitly.
3. Small n per position. Vincent et al. [15] have n = 44 QBs; the 2023 to 2025 classes give roughly a few dozen players per position with usable snaps, so use shrinkage or hierarchical models.
4. Multiple comparisons. Cook et al. [16] ran 35 correlations; Vincent et al. [15] many outcomes. Pre-register a short list of features and outcomes, or control false discovery.
5. Regression to the mean and noisy outcomes. Wolfson et al. [8] attribute much of the QB error to noise. Single-season rate stats are noisy.
6. Playing-time selection. Outcomes exist only for players who get snaps; rate stats depend on role (Teramoto's WR yards per reception). Use tracking-based per-snap outcomes with opportunity controls.
7. Reliability. Official 40 and 3-cone have high test-retest reliability in one football sample [46] (ICC 0.91 to 0.96, CV 1.2 to 1.9%), but that does not cover within-session, within-drill noise from tracking systems; Buchheit [37] shows acceleration-derived counts are unreliable across units. Combine drills are performed once or twice, with a self-selected start, in a dome, without pads for the 40; between-year drift in timing and the surface also matter (general knowledge).
8. Collinearity of summary times. Robbins [5] and Agar-Newman [22] show splits and drills are highly redundant; new features need to show incremental information beyond the official times and size.

---

## Gaps (not found in Combine data as of my searches)

I searched PubMed (title and abstract "Combine" queries, 66 hits scanned), Crossref snippets, and general web. Absence here means "I did not find", not "does not exist". Many orthopedic papers (injuries at the Combine) are irrelevant and were skipped.

1. Phase-level acceleration in the 40 from continuous data: Clark 2019 used three split times. No study fits tau, vmax, F0, Pmax or DRF per athlete from a continuous tracking trace at the Combine, nor relates them to NFL outcomes.
2. Deceleration into cuts in 3-cone, shuttle and gauntlet: no Combine paper measures braking intensity, braking distance or time to re-accelerate. Harper 2022 [40] gives the framework only.
3. COD deficit style measures for Combine drills: the 3-cone and 5-10-5 are only reported as total times; no deficit against a matched linear sprint per athlete from Combine data.
4. Curve running: no Combine-based curvilinear analysis (gauntlet and the L of the 3-cone have curved or rounded paths); curve literature is soccer with n = 17 to 33.
5. Fatigue and repetition: players run 40s twice and drills in blocks; no study of attempt-to-attempt change, within-session fatigue or warm-up order using tracking.
6. Left versus right asymmetry: Hickey 2009 [53] (V for citation) did a field-test asymmetry report at a Combine setting in a methodological report on lower-extremity asymmetries; I did not read it. No link found between tracking-derived left/right turn differences and NFL outcomes. Fílter 2021 [44] shows turn-direction dominance in soccer.
7. Consistency across repetitions as a feature (variance of splits, gate-to-gate path): not studied.
8. Combine-to-game transfer using tracking on both sides: Nacua and Coleman [50] are anecdotes; no systematic study correlates Combine tracking speeds and game top speed or in-game acceleration, by position, for the 2023 to 2025 classes.
9. Path-based features (curved path in the gauntlet, lateral deviation in 40, pass-rush and OL mirror drill geometry): not found.
10. Tracking measurement error for RFID acceleration: no independent validity paper found; Varley and Buchheit are GPS.

Most promising for novelty: items 1 to 3 and 8 (continuous-curve phase profiling, deceleration into the cut, and tracking-to-tracking transfer) because each is a direct consequence of having the 10 Hz trace.

---

## References (numbered)

1. Kuzmits FE, Adams AJ. The NFL combine: does it predict performance in the National Football League? J Strength Cond Res 2008;22(6):1721-1727. DOI 10.1519/JSC.0b013e318185f09d. PMID 18841077. https://pubmed.ncbi.nlm.nih.gov/18841077/ (verified, abstract seen)
2. Sierer SP, Battaglini CL, Mihalik JP, Shields EW, Tomasini NT. The National Football League Combine: performance differences between drafted and nondrafted players entering the 2004 and 2005 drafts. J Strength Cond Res 2008;22(1):6-12. DOI 10.1519/JSC.0b013e31815ef90c. PMID 18296949. (verified, abstract seen)
3. Robbins DW. The National Football League (NFL) combine: does normalized data better predict performance in the NFL draft? J Strength Cond Res 2010;24(11):2888-2899. DOI 10.1519/JSC.0b013e3181f927cc. PMID 20938353. (verified, abstract seen)
4. Robbins DW. Positional physical characteristics of players drafted into the National Football League. J Strength Cond Res 2011;25(10):2661-2667. DOI 10.1519/JSC.0b013e318208ae3f. PMID 21886010. (verified citation; abstract not read)
5. Robbins DW. Relationships between National Football League combine performance measures. J Strength Cond Res 2012;26(1):226-231. DOI 10.1519/JSC.0b013e31821d5e1b. PMID 22201696. (verified, abstract seen)
6. Lyons BD, Hoffman BJ, Michel JW, Williams KJ. On the predictive efficiency of past performance and physical ability: the case of the National Football League. Human Performance 2011;24(2):158-172. DOI not confirmed. https://lida.sport-iat.de/ta/Record/4021294 (verified citation and abstract; sample size 764 from press coverage, unverified)
7. Berri DJ, Simmons R. Catching a draft: on the process of selecting quarterbacks in the National Football League amateur draft. J Prod Anal 2011;35(1). DOI 10.1007/s11123-009-0154-6 (from Lancaster repository export; pages disputed between sources: 35-47 or 37-49). https://ideas.repec.org/a/kap/jproda/v35y2011i1p37-49.html (verified abstract only; DOI and pages to be checked)
8. Wolfson J, Addona V, Schmicker RH. The quarterback prediction problem: forecasting the performance of college quarterbacks selected in the NFL draft. J Quant Anal Sports 2011;7(3). DOI 10.2202/1559-0410.1302. https://www.degruyterbrill.com/document/doi/10.2202/1559-0410.1302/html (verified citation via Crossref; abstract via snippet)
9. Mulholland J, Jensen ST. Predicting the draft and career success of tight ends in the National Football League. J Quant Anal Sports 2014;10(4):381-396. DOI 10.1515/jqas-2013-0134. (verified via Crossref and IDEAS record)
10. Projecting the draft and NFL performance of wide receiver and tight end prospects. Chance (ASA). https://chance.amstat.org/?p=11022 (unverified; authors and year not confirmed; presumably Mulholland and Jensen)
11. Pitts J, Evans [first names not confirmed]. Evidence on the importance of cognitive ability tests for NFL quarterbacks. Applied Economics 2018;50(27):2957-2966. https://ideas.repec.org/a/taf/applec/v50y2018i27p2957-2966.html (verified citation; abstract via snippet)
12. Teramoto M, Cross CL, Willick SE. Predictive value of National Football League Scouting Combine on future performance of running backs and wide receivers. J Strength Cond Res 2016;30(5):1379-1390. DOI 10.1519/JSC.0000000000001202. PMID 27100168. (verified, abstract seen)
13. Park P. Does the NFL Combine really matter. Undergraduate research report, UC Berkeley (supervisor D. Aldous), August 2016. https://www.stat.berkeley.edu/~aldous/Research/Ugrad/Paul_Park.pdf (verified, text seen; not peer reviewed)
14. Hedlund DP. Performance of future elite players at the National Football League Scouting Combine. J Strength Cond Res 2018;32(11):3112-3118. DOI 10.1519/JSC.0000000000002252. (verified abstract seen)
15. Vincent LM, Blissmer BJ, Hatfield DL. National Scouting Combine scores as performance predictors in the National Football League. J Strength Cond Res 2019;33(1):104-111. DOI 10.1519/JSC.0000000000002937. https://digitalcommons.uri.edu/kinesiology_facpubs/89 (verified, abstract seen)
16. Cook J, Ryan GA, Snarr RL, Rossi S. The relationship between the National Football League Scouting Combine and game performance over a 5-year period. J Strength Cond Res 2020;34(9):2492-2499. DOI 10.1519/JSC.0000000000003676. PMID 32459737. (verified, abstract seen)
17. Frank DJ, King MJ, Dennard CD, Macnamara BN. Discriminant function analysis reveals which combination of measures from the NFL Scouting Combine predict NFL performance. J Expertise 2023;6(2):130 onward. https://www.journalofexpertise.org/articles/volume6_issue2/JoE_6_2_Frank_etal.pdf (verified, text seen)
18. Rishis E, Johnston K, Baker J. On the predictive validity of the National Football League combine: does it forecast future success? J Sports Sci 2023;41:217-231. DOI 10.1080/02640414.2023.2207853. PMID 37150872. (verified, abstract seen)
19. Szekely B, Sinnott C, Halow S, Ryan G. NFL career success as predicted by NFL Scouting Combine. arXiv:2303.05774, 2023. https://arxiv.org/abs/2303.05774 (verified, preprint)
20. LaPlaca DA, McCullick BA. National Football League Scouting Combine test results of elite-level National Football League players. Res Q Exerc Sport 2025;96:545-554. DOI 10.1080/02701367.2024.2448827. PMID 39918989. (verified, abstract seen)
21. Doyle BP, Stanelle ST, Riechman SE, Mann JB. The NFL Scouting Combine explains within-position physical performance variance but is a poor predictor of draft outcomes. J Strength Cond Res 2027;41(1):55-62 (epub Aug 2026). DOI 10.1519/JSC.0000000000005654. PMID 42641168. (verified, abstract seen)
22. Agar-Newman DJ, MacRae F, Tsai MC, Klimstra M. Predicting sprint performance from the vertical and horizontal jumps in National Football League Combine athletes. J Strength Cond Res 2024;38:1433-1439. DOI 10.1519/JSC.0000000000004799. PMID 39072656. (verified, abstract seen)
23. Bruchhaus S, Kerr M. NFL Combine by position: how do the 40-yard dash and other drills predict NFL success. Sumer Sports, 24 Feb 2026. https://sumersports.com/the-zone/nfl-combine-by-position-how-do-the-40-yard-dash-and-other-drills-predict-nfl-success (verified page text; not peer reviewed)
24. PFF. 40-yard dash vs football production: do faster running backs deliver more / faster receivers. https://pff.com/news/40-yard-dash-vs-football-production-do-faster-running-backs-deliver-more and https://pff.com/news/40-yard-dash-vs-football-production-do-faster-receivers-deliver-more (unverified: snippets only)
25. FiveThirtyEight. Faster NFL prospects aren't always better. https://fivethirtyeight.com/features/faster-nfl-prospects-arent-always-better (unverified: snippet only)
26. Platte KL. Relative Athletic Score. https://ras.football (unverified: description from a SteelersDepot and Pro Football Network search snippets)
27. Speed Score formula and critique: Dynasty League Football, "BAS3: a new measure of overall athleticism", 1 Oct 2015. https://dynastyleaguefootball.com/2015/10/01/bas3-a-new-measure-of-overall-athleticism/ (unverified: snippet; original authorship of Speed Score not confirmed)
28. SackSEER. https://en.wikipedia.org/wiki/SackSEER (unverified: secondary; original Football Outsiders Almanac 2010 chapter not seen)
29. NFL Next Gen Stats Analytics Team. Next Gen Stats draft model can predict prospects' pro success. NFL.com, about Feb 2020 (date inferred). https://www.nfl.com/news/next-gen-stats-draft-model-can-predict-prospects-pro-success-0ap3000001103347 (verified page text)
30. Associated Press. NextGen Stats team unveils new tool (Combine IQ), 27 Feb 2025. https://www.washingtontimes.com/news/2025/feb/27/new-tool-revealed-nfl-nextgen-stats-team-assist-fans-combine-results/ (unverified: page blocked, content from search summary)
31. Samozino P, Rabita G, Dorel S, Slawinski J, Peyrot N, Saez de Villarreal E, Morin JB. A simple method for measuring power, force, velocity properties, and mechanical effectiveness in sprint running. Scand J Med Sci Sports 2016;26(6):648-658. DOI 10.1111/sms.12490. (DOI and title verified via search; author list and pages from memory, unverified)
32. Sprint model description, R package shorts. https://cran.r-project.org/web/packages/shorts/readme/README.html (secondary, search snippet only)
33. Clark KP, Rieger RH, Bruno RF, Stearne DJ. The National Football League Combine 40-yd dash: how important is maximum velocity? J Strength Cond Res 2019;33(6):1542-1550. DOI 10.1519/JSC.0000000000002081. PMID 28658072. (verified, abstract seen)
34. Brechue WF, Mayhew JL, Piper FC. Characteristics of sprint performance in college football players. J Strength Cond Res 2010;24(5):1169-1178. DOI 10.1519/JSC.0b013e3181d68107. (verified citation via search, abstract level)
35. Nagahara R, Naito H, Morin JB, Zushi K. Association of acceleration with spatiotemporal variables in maximal sprinting. Int J Sports Med 2014;35(9):755-761. (unverified: from search snippet; DOI not captured)
36. Varley MC, Fairweather IH, Aughey RJ. Validity and reliability of GPS for measuring instantaneous velocity during acceleration, deceleration, and constant motion. J Sports Sci 2012;30(2):121-127. DOI 10.1080/02640414.2011.627941. PMID 22122431. (verified, abstract seen)
37. Buchheit M, Al Haddad H, Simpson BM, Palazzi D, Bourdon PC, Di Salvo V, Mendez-Villanueva A. Monitoring accelerations with GPS in football: time to slow down? Int J Sports Physiol Perform 2014;9(3):442-445. DOI 10.1123/ijspp.2013-0187. PMID 23916989. (verified, abstract seen)
38. Delaney JA, Cummins CJ, Thornton HR, Duthie GM. Importance, reliability, and usefulness of acceleration measures in team sports. J Strength Cond Res 2018;32(12):3485-3493. DOI 10.1519/JSC.0000000000001849. (partly verified: repository record and search snippet; results not read)
39. Harper DJ, Carling C, Kiely J. High-intensity acceleration and deceleration demands in elite team sports competitive match play: a systematic review and meta-analysis of observational studies. Sports Med 2019;49:1923-1947. DOI 10.1007/s40279-019-01170-1. https://pmc.ncbi.nlm.nih.gov/articles/PMC6851047 (verified abstract level)
40. Harper DJ, McBurnie AJ, Dos' Santos T, Eriksrud O, Evans M, Cohen DD, Rhodes D, Carling C, Kiely J. Biomechanical and neuromuscular performance requirements of horizontal deceleration: a review with implications for random intermittent multi-directional sports. Sports Med 2022;52(10):2321-2354. DOI 10.1007/s40279-022-01693-0. https://pmc.ncbi.nlm.nih.gov/articles/PMC9474351 (verified, text partly read)
41. Wellman AD, Coad SC, Goulet GC, McLellan CP. Quantification of competitive game demands of NCAA Division I college football players using global positioning systems. J Strength Cond Res 2016;30(1):11-19. DOI 10.1519/JSC.0000000000001206. PMID 26382134. (verified, abstract seen)
42. Nimphius S, Callaghan SJ, Spiteri T, Lockie RG. Change of direction deficit: a more isolated measure of change of direction performance than total 505 time. J Strength Cond Res 2016;30(11):3024-3032. DOI 10.1519/JSC.0000000000001421. (verified, abstract seen)
43. Loturco I et al. Curve sprint deficit in soccer players (Biology of Sport 2020). https://www.termedia.pl/doi/10.5114/biolsport.2020.96271 (unverified: snippet only; full author list and title not captured)
44. Fílter A et al. Curve sprint, linear sprint, COD and interlimb asymmetries in soccer players. J Hum Kinet 2021. (unverified: snippet only; full citation not captured)
45. Freitas et al. J Sports Med Phys Fitness 2020; Kobal et al. Int J Environ Res Public Health 2021;18(5):2306 (unverified: snippets)
46. Relationship between agility tests and short sprints, J Strength Cond Res 2016, NCAA D-I football, n = 64. https://scholarship.miami.edu/esploro/outputs/journalArticle/Relationship-Between-Agility-Tests-and-Short/991031786513802976 (unverified: record snippet; authors not captured)
47. Fox Sports and other summaries of Next Gen Stats fastest speeds, e.g. https://www.foxsports.com/stories/nfl/who-10-fastest-players-nfl-next-gen-stats-era (unverified: snippets)
48. Wellman AD et al. Quantification of accelerometer derived impacts associated with competitive games in NCAA Division I college football players. J Strength Cond Res 2017. https://research.bond.edu.au/en/publications/quantification-of-accelerometer-derived-impacts-associated-with-c/ (unverified: snippet)
49. Bleier E. Measuring the difference between game speed and timed speed in the NFL. InsideHook, 15 Jan 2021. https://www.insidehook.com/sports/measuring-the-difference-between-game-speed-and-timed-speed-in-the-nfl (verified page text)
50. Smith MD. Player tracking data gains value at the Combine after Puka Nacua stood out last year. Pro Football Talk (NBC Sports), 4 Mar 2024. https://www.nbcsports.com/nfl/profootballtalk/rumor-mill/news/player-tracking-data-gains-value-at-the-combine-after-puka-nacua-stood-out-last-year (verified page text)
51. Zebra Technologies. Chalk Talk: how RFID tech is used to track player movements at the 2022 NFL Combine. https://www.zebra.com/us/en/blog/posts/2022/chalk-talk-episode-2-how-rfid-tech-used-to-track-player-movements-at-2022-nfl-combine.html (unverified: search snippet; promotional)
52. NFL Next Gen Stats Combine pieces, e.g. https://amp.nfl.com/videos/top-speed-at-10-yards-in-40-yard-dash-next-gen-stats and https://nfl.com/videos/top-5-fastest-wr-speeds-in-40-yard-dash-at-2025-nfl-scouting-combine-next-gen-stats (unverified: titles only)
53. Hickey KC, Quatman CE, Myer GD, Ford KR, Brosky JA, Hewett TE. Methodological report: dynamic field tests used in an NFL combine setting to identify lower-extremity functional asymmetries. J Strength Cond Res 2009;23(9):2500-2506. DOI 10.1519/JSC.0b013e3181b1f77b. PMID 19910824. (verified citation from PubMed record; abstract not read)

Not found or not cited because unverifiable: "Meil / Dhar" combine metrics by position; Mulholland and Jensen 2019 details; Football Outsiders Explosion Index and Playmaker Score; Delaney/Chelly and Denis details; Reel Analytics, Tracking Football, Telemetry Sports pieces; Sloan papers on Combine tracking; Mike Band authorship of NGS draft model.
