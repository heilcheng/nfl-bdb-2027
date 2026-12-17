# NFL Big Data Bowl 2027: Discussion and Code tab research

Source: https://www.kaggle.com/competitions/nfl-big-data-bowl-2027 (Discussion sorted by votes, 7 pages; Code tab sorted by Most Votes). Read on 2026-12-17. Thread URL pattern: https://www.kaggle.com/competitions/nfl-big-data-bowl-2027/discussion/<id>. Host staff seen: Tom Bliss ("Competition Host"), Addison Howard, Paul Mooney ("Kaggle Staff"). No reply by Michael Lopez or Ally Blake was seen in the threads read. The page header shows the submission due Jan 7, 2027 at 7:59 AM GMT+8 and "21 days to go".

Thread ids below are shortened to the number; prefix with the pattern above.

## Host answers and rules clarifications

Tom Bliss unless stated. Quotes are short and exact except that dashes in the originals were replaced by commas.

Scope of linkage and judging
- Null results pass. Thread 751016: "Yes this would work as a submission -- there is not a requirement for a positive link." Thread 749298: "Yes that passes", and "we will not grade based purely off what specific results are found."
- In-game movement counts as "game performance". Thread 749298: "Top speed or similar metrics are definitely fine to be used in that context." Thread 760644 (Gate 1): "Yes -- that would qualify as a performance outcome." and "Using in game movement such as speed or acceleration is fine to use as an outcome metric." Thread 751293: "Performance metrics such as speed/acceleration or related are okay to use."
- Preseason and postseason plays may be used. Thread 746425: "You are welcome to use preseason or postseason outcomes as part of your submission."
- Word and figure limits (thread 746425): the limits apply "to the writeup only (not including any sort of appendix in the writeup itself)". The attached notebook is outside the count (the asker's question; host answer was "Yes").
- No prediction competition: thread 746521, "There are no plans to launch a prediction competition this year."
- Judges run notebooks with internet on: thread 748879, answer "Yes".
- Hackathon submission count (thread 755928): "individuals can only submit once and cannot submit both as a team and individual."
- Finalists (thread 746425): the Indianapolis presentation "cannot be given remotely and any winning participant who does not come to Indianapolis would be ineligible for the grand prize"; travel and lodging covered by the NFL; initial submissions are graded and awarded before travel planning.
- Employee of AWS (thread 748716): "You are welcome to participate, but ineligible to win a prize."

Pre-registration hashes
- Addison Howard, pinned thread 759621: "these posts aren't needed, and judges won't consider them. Submissions are judged only on what's in your final Writeup and any attached notebook ... Forum posts have no effect on judging." Suggested alternatives: save a version of a private Kaggle notebook or dataset (each version is timestamped), commit to git and cite commit hash and date in the writeup, or describe the pre-registration inside the writeup. "please don't create new topics for hashes or timestamps." Also asks that AI agents do not post to the forum on a participant's behalf. Many earlier hash threads exist (see Thread index).

External data and AI tools
- External data is allowed if public and free. Thread 751293: "All of that is fine" (nflverse via nflreadpy, Grinding the Mocks expected-draft-position dataset, pinned copies as a Kaggle dataset were the asker's items; the host answer was about the list overall). Thread 751037: "Using external data on player salaries is appropriate for a submission as long as it is publicly available and free."
- Earlier Big Data Bowl data (thread 759641). Tom: "any public/external data is allowed, your submission should focus on the data from the 2027 Big Data Bowl." Addison Howard: "you can use previous BDB data to augment 2027 BDB work, assuming the data is available and license is permissive, however the judges are primarily focused on submissions that predominantly use the data provided as the core of their submission." Thread 751476: "The 2027 BDB should focus on tracking data from this competition only."
- Raw data from the 2025 Big Data Bowl (thread 760842): "Given the raw data from the 2025 Big Data Bowl is removed and no longer public, you are not allowed to use any of the raw data." Aggregates derived from this year's 2025-season data are fine ("Anything like above derived from the 2027 Big Data Bowl data is of course fine to use").
- AI tools (thread 747086, Paul Mooney, Kaggle Staff): "A private cloud workspace and an AI coding assistant are both fine. External tools and models, LLMs included, are allowed under General Rules section 2.6, as long as they're reasonably accessible and low cost." Thread 750322: Tom points to 747086 and does not add new rules; follow-ups about sending raw rows to cloud LLMs under rule 2.4 were not answered by staff in the thread.
- Notebook license (thread 761464, Addison Howard): public notebooks are "released under Apache 2.0 by default and the license cannot be changed"; an Apache notebook may install and import externally hosted packages under their own licenses; winning submissions must be under an OSI-approved license that does not limit commercial use (GPL status is "a legal call we can't advise on").
- Video (threads 764179, 759903): participant asks about embedding a 17 second screen recording of broadcast footage in a writeup video. No staff answer seen.

Tracks and eligibility
- No separate registration for the University Track (thread 750743, Addison Howard): "You just need to submit your writeup to the University Track at the submission point. Student verification may be required if you are selected as a winner."
- Graduating before the deadline is allowed: thread 751492 ("Yes they are eligible!"), thread 748725 ("You are allowed to participate in this track. We will verify student statuses for all university winners").
- Undergraduate versus graduate is inconsistent. Thread 749065: Tom answered "Undergraduate only" with the link https://www.kaggle.com/competitions/nfl-big-data-bowl-2027/overview/tracks-and-awards. When the asker quoted the NFL site ("Undergraduate/Graduate Track"), Tom replied: "Thanks for the note -- we will update the website as that is an error." One public notebook author describes a "University Track, Graduate Category" entry (thread 750719). Check the live Overview tracks page before submitting. Threads 754488, 757018, 748026, 749037, 768007 (other eligibility questions) could not be read, see Could not read.

Data answers by the host are listed in the next section.

## Data facts and gotchas

Cohort and coverage
- Cohort: 510 players (thread 753540). Tom: "It includes all players who have 6+ combine drills in tracking", clarified as "6 attempts" (not 6 distinct drill types). Players like Nick Emmanwori are absent because they likely missed this criterion (thread 753680). No more data is planned (threads 750096, 752346, 753680).
- game_tracking contains only the Combine cohort, drafted 2023-25, so fewer than 22 players per play (thread 752544, Tom). One participant measured 156 unique nfl_ids in the 2023 file, median 1 tracked player per play, 56 percent of plays with exactly one tracked player; QB and OL trajectories are absent, so QB-relative features cannot be built (thread 751278, https://www.kaggle.com/code/hansamaqht/stopwatch-against-sensor-combine-to-pressure). Source: 751278.
- WR and TE rows exist only on plays where they ran a route (thread 748491, Tom: "Yes that is by design"). Measured coverage by a participant: DB, DL, OL tracked on 99.95 percent or more of career snaps, WR 60.70 percent, TE 41.73 percent. Thread 756623, Tom: "A route ran means a player attempted to get open to catch a pass. Pre-snap penalties and routes being ran are the only two causes for rows being excluded. The exclusion rules apply for all season_types."
- Unmatched keys (threads 747584, 747108): participants counted 2,497 tracking player-play keys with no player_play row (WR 1,760, TE 721, FB 16; 2023: 449, 2024: 857, 2025: 1,191; 2,233 REG, 79 POST, 185 PRE) and 1,750 player_play rows with no tracking. Tom: tracking missing from player_play means the play was killed by a pre-snap penalty; player_play missing from tracking means a WR or TE who did not run a route (assume blocking).
- 13 of the 510 players never reached the field and have no in-game record (thread 747108, Tom); a participant counts 497 players in player_play and 1,001 of 1,002 games.
- Row counts: the Data page row counts were wrong. Thread 747584 (WWJY): player_play 314,197 actual rows (listed 316,338); game_tracking 3,665,443 (2023), 7,827,944 (2024), 11,160,903 (2025). Tom: "We removed the data description information from the data tab ... You are not missing any filters ... you can assume the CSVs contain the full dataset." combine_tracking has 463,189 rows and 6,310 attempts (thread 747108, participant count; a notebook elsewhere uses 6,301 attempts, thread 760108).
- FBs (thread 750096): "FBs will typically attend the combine as an RB or TE. There is no specific matching as it depends on the specific player." nfl_position in players.csv is the player's current position this season; use combine_results.csv position for draft position (thread 748531).

Combine tracking definitions
- BALL rows: the Data dictionary said nfl_id is null for BALL; actually nfl_id is never null. Tom (thread 747108): "the data dictionary was incorrect so we updated it. When the entity type is ball, the nfl_id represent the corresponding player in given event_id." Ball frames appear only in SKILL_DRILLS_WR and SKILL_DRILLS_TE, 551 of 6,310 attempts, 54 players (37 WR, 16 TE, 1 FB) per a participant count; thread 752544: BALL appears only for 2025 "due to data availability". Filter entity_type == PLAYER before movement features.
- Clip boundaries: for every drill the first frame is drill start and the last frame is drill end (threads 751371, 748656, 748921). There is no official start timestamp, no event_id to video mapping, no attempt-to-official-time mapping. Official forty and ten_yd_split are the best attempt, not matched to any tracked attempt.
- Coordinates: same coordinate system as game tracking (Data tab); combine drills can occasionally go outside 0-120 by 0-53.33 (thread 751371). Dash runs approximately from x=10 to x=50; Tom suggests finding exact start from player speed.
- dis: Tom allowed x/y distance instead (thread 751545): "You are welcome to use distance from x/y if you prefer." A participant found sum of dis is about one third of x/y path length in the 3-cone and shuttle (5.7 vs 14.9 yd short shuttle; 7.7 vs 22.6 yd 3-cone; 36.3 vs 40.5 yd 40-yard dash) in all three years. Thread 764565 (papajams, not host confirmed): combine dis is in metres (ratio 0.914 of x/y path, equals 1/1.0936) while game_tracking dis is yards (ratio 0.9995); treating combine dis as yards makes path efficiency exceed 1.0 on 99.5 percent of dashes. Also dir at near-zero speed is noise (angular velocity up to about 1,800 deg/s for a stationary athlete); mask below a speed floor. Host confirmation of the metres claim was not seen.
- a (acceleration): "a is magnitude and never is negative. If you want a signed acceleration you could derive it by change in x/y." and "a is measured through the device and not by taking the raw change in speed", so a can be 0 while speed changes (thread 761103). Same answer in 748921 ("Acceleration is a magnitude").
- Cross-season: Tom says no sensor change, "very limited changes to the technology", some smoothing in the pipeline, drills the same across years, attempt inclusion rules the same (threads 750136, 752669, 751371). Participant caveats not host-confirmed: 2024 BACK_PEDAL_AND_TRANSITION_45_DEGREE_REACTION reps are truncated before the break (median rep 6.0 s in 2024 vs 11.6 s in 2023; median max deceleration 0.01 vs 3.6 yd/s2) and 2025 coordinates are not quantised the way 2023-24 are (x on a 1/60 yd grid, s on a 1/300 yd/s grid), median DB peak speed 0.12 yd/s lower in 2025 (thread 747105, https://www.kaggle.com/code/yumekohata/db-drills-decoded-cb-s-tracking-2024-data-trap). Pooling years can create fake attempt-to-attempt correlation (r 0.80 pooled, about 0 within year). COMEBACK_ROUTE_RIGHT median depth 18.4, 18.0, 16.2 yd across 2023-25 per a participant; Tom: official length is 18 yards, assume no differences (thread 750136).
- Game tracking a, 2023 vs 2024-25 (thread 756061): a participant saw p95 first-second acceleration about 0.9 yd/s2 higher in 2023 (4.86, 3.90, 3.80). Tom: "There is no difference in measurement across seasons. The difference ... could be a function of which positions/players received more play time." The participant later agreed the relation between a and frame-to-frame speed change is the same in all seasons.
- LEFT/RIGHT in drill names looks like alignment side, not break direction (thread 749574, participant analysis of turn direction: SPEED_OUT_LEFT 86 percent counter-clockwise, COMEBACK_ROUTE_RIGHT 74 percent clockwise, DAGGER_ROUTE_LEFT 75 percent clockwise, PULL_RIGHT drills 83 to 98 percent counter-clockwise).
- Route labels: no COMEBACK category in NFL route_ran (HITCH exists); "There is no direct mapping -- I think making assumptions about routes that may be similar would be the best option." (thread 750136). Few repeats: 36/28/34 WRs with comeback tracking but only 1/5/6 with multiple attempts.
- Attempt count and chronology: attempts included depend on whether the extra attempt occurred and data quality (thread 750136).

Drill protocols
- DL PASS_RUSH_DRILL (thread 748656): starts on the offensive left hash at the 35 yard line; large dummies 4 yd from the center on each side, second set 4 yd behind; finish cone 7 yd behind the center. Left side uses a rip, right side a swim. Start on right if initial position nearer (X=45, Y=23.75), on left if nearer (X=45, Y=30.25). Right start: first bag (45, 23.75), second (49, 24.25), finish through Y=39. Left start: first bag (45, 30.25), second (49, 29.75), finish through Y=15. "There is no mapping for rip/swim." Free video examples only via YouTube.
- OL PASS_RUSH_DROP (thread 751165): done twice, "3-Point Stance (RIGHT) and a 2-Point Stance (LEFT)"; aiming cone at 2 yd, hips open at the 4 yd cone, finish cone at 10 yd in the middle. "There is no attempt event_id or attempt convention for right vs left. The only way to determine is the side/direction of the drill." Both reps start near X=44.8, Y=27.0 (participant).
- Position drill descriptions are written out only for a limited number of drills (Tom, 751165). A participant points to https://www.scribd.com/document/377796804/Combine-Drills for a regional combine drill list (thread 754304, unverified).

player_play definitions (thread 746678, 751575, 748921, 754105, 748531, 748548)
- blitzing is TRUE when the defender was rushing the passer ("The column is true if the defensive player was rushing the passer"). It "includes all pass rushers". All pass rush opportunities: filter pass_result != "" (all dropbacks).
- Pressure NA when blitzing TRUE means no pressure. quick_pressure FALSE means pressure occurred but not quick; quick_pressure NA with a time_to_pressure present: "I would assume it is a non-quick pressure". player_get_off is NA if the player never crosses the line of scrimmage (rare) or for a pre-snap-penalty play; it covers the full play. "You can assume all data in any of the datasets is correct."
- Sack is the official NFL stat (QB tackled behind the line). Sacks may exist without pressure times because "The tracking data sometimes has missing or mislabeled events". Quick pressure is "calculated from time to pressure". Pressure metrics are described at https://www.nfl.com/news/next-gen-stats-introduction-to-pressure-probability and in the Data tab dictionary (host defers sack_allowed, extended_sack_allowed, player_get_off to the data dictionary, thread 748548).
- OL fields: NA pressure_allowed "can mean there was not a blocking assignment" and "there was no true blocking matchup" (threads 754105, 748921). Help blocks: pass_rushers_encountered counts a double-teamed rusher for both blockers (thread 748531); whether pressure_allowed is TRUE for both blockers was asked and not answered.
- No screen-play column (thread 748531). Workarounds from Tom: filter pass length less than or equal to 0, or join nflreadr FTN charting.
- separation_at_pass_forward is calculated against all on-field defenders before the cohort filtering (thread 752544).
- player_career_successes: regular season only; ball data is included only where available (thread 752544). 0 versus no data was not answered.
- NGS scores (combine_results, threads 751131, 751476): published before each draft, inputs contain no Combine tracking information; the athleticism score uses different drills per position and missing drill values are imputed; college production score model details are not shared.
- lined_up_position uses the literal string "NA" for plays killed by a pre-snap penalty (1,383 rows); pandas converts it to missing (thread 747108).
- 40-yard dash timing (threads 752809, 751371): participant timing of tracked runs is a median 0.17 s slower than official times (SD 0.11 s, 355 players) and about 5 percent land within 0.05 s; 226 of 793 tracked attempts stop before 40 yd from the start. Tom: no official start time, approximately the first frame. peak_pressure_probability_allowed: same game tracking and same model across the three seasons.
- Timezone, unrounded quick-pressure boundary (87 records at exactly 2.5 s with quick_pressure FALSE) and 2.5 s rule: not answered precisely.

## Ideas other participants have described

Counts are approximate and based only on forum posts and notebook titles seen. "Crowded" flags where several unrelated people converged.

Crowded (many posts or notebooks)
- Deceleration, braking and re-acceleration for WR and DB, change of direction: Haydon Nazar "Deceleration Weapon: WR Braking vs DB Recovery" (thread 753180; mass-adjusted braking Z-brake; notebook https://www.kaggle.com/code/haydonnazar/the-deceleration-weapon-wr-braking-vs-db-recovery, 28 votes); Afreed "Beyond the Stopwatch" (thread 750719; Savitzky-Golay filtering, six kinematic pillars, K-Means and PCA archetypes, Movement-Adjusted Draft Value, claims R2 0.013 to 0.355 for route separation); Taek-Su Kim (thread 754680; braking and re-acceleration windows, own result: 40-yard and GAUNTLET speed features did not improve on a body-measurement baseline for separation at the throw in 61 WR/TE); notebook "NFL BDB 2027 WR Braking Closure Check"; "Kinematic Translation of Combine Sensor Dynamics" (mono-exponential sprint, curvature, jerk, COD efficiency).
- Combine top speed versus game top speed, "does Combine speed show up in NFL": Harshit Kumar (thread 754958; pooled slope 0.35 SD per SD [0.24, 0.45], 419 player-seasons, 248 players; 2025 out-of-time n=64 slope 0.38 [0.20, 0.57]; held-out R2 gain 0.13 [0.00, 0.23]); radozaprazny (thread 758029; top speed, 1-second burst, peak braking with one code path on combine and game tracking, reliability ceilings, out-of-time 2025, snap counts needed to match Combine reliability, draft market via Grinding the Mocks); notebooks "Combine tracking and regular-season speed", "Before you grade game speed", "The Name Swap Test for Combine Speed".
- Measurement reliability and traps: Dariush Afshar audit notebook (50 votes, "Speed r=0.95, Start r=0.28": tracking reproduces speed but not the start; sample-size and minimum detectable correlation sections); Yumeko DB drill traps (thread 747105); papajams dis units (thread 764565); "One Rep Is Not a Measurement"; Chidera Onyebu body-size controls (threads 759436, 759441); "Read the Combine Through Body Size". Body size and sub-position controls are a recurring theme.
- Pass rush get-off and bend for DL: notebooks "Bend Before Sacks" (Kim Tae Heon; claims movement leads pressure and Combine tracking previews it for interior linemen; negative control on OL), "Bending the Arc: Pass-Rush Bend 10 Hz Analysis", "Bend Power Combine Tracking NFL"; hansama.qht (thread 751278, rusher-frame mechanics); PatrickM (thread 751037, interior DL burst predicts pressure +0.354 SD per SD, n=64, sacks +0.317, 40-yard and 10-yard split do not carry pressure signal, then a free-agency role premium with contract data, public repo https://github.com/PatrickMockridge/nfl-big-data-bowl-2027); Hossam Alayet "Launch Through Contact" (thread 754123, 2026 out-of-time test with PFR pressure rate).
- Pre-registered out-of-time 2026 tests (many threads): Kayode Adeniyi 754888, Yihang Xu 754889, Ricky 752972, Salty Taro 759351, Piotr Jagusiak 753536, Rodrigo Ferro 755213, Alper Aksakal 757472, Navya Devadiga 753394, Batyrk K 751739/746425, Inevitable 761868, Akhyar Ahmad 752804 ("Trench First Step"), Jennifer Evangelista 755165 (OL "Lateral Burst" wave drill, 36 linemen in the 2025 class). Host says these are ignored by judges, so they are not a differentiator.

By position group or drill
- WR and TE: Afreed (above); Haydon Nazar; Taek-Su Kim (separation vs man and zone, 61 players); Jason Keen comeback-drill comparability audit (thread 750136); Karthikeya Thatipamula LEFT/RIGHT turn analysis (thread 749574); Woosung Yoon "Athletic Transfer Index" (thread 766074: actual off-ball impact beats Combine projection, within-position z-score; off-ball separation season-to-season r = +0.64; named examples such as Derius Davis, Tucker Kraft, T.J. Bass, Joe Alt, Zach Frazier); notebook "Combine Mechanics and Separation at the Throw" and "Same Drill, Different Route".
- DB: Kerem Toker Turn Score (thread 758029 and its updates: DB Combine cornering Turn Score adds information over first 50 NFL snaps; vertical-route separation test not shown, +0.10 yd per SD [-0.11, 0.31], 54 DBs; snap-level turn value split-half reliability 0.78 and Turn Score link 0.34 [0.11, 0.51]; reliability of game separation is very low, about -0.02 between halves); Yumeko CB versus S drills; Haydon Nazar DB recovery.
- DL: items under pass rush above; PatrickM interior DL burst; Alioune Sarr (thread 748104: peak acceleration in drill-specific tracking such as pass-rush drops and lateral wave drills predicts career longevity (total snaps) better than the 40-yard dash; LightGBM RMSE 799.55 to 649.94 on snaps; Simpson's paradox when position is ignored).
- OL: Nathan Jacob "Beyond the 40: OL Pass Protection" notebook (pass-pro mirror drill, Pass Protection Readiness Score); Jennifer Evangelista lateral burst (thread 755165); ziyang zhang OL pressure_allowed denominator question (threads 755366, 754105); Woosung Yoon ATI includes OL standouts; Bend Before Sacks uses OL as negative control.
- Draft market and value: Dariush Afshar "Who Beat Their Combine" (how much the Combine adds beyond the draft; held-out class; team ranking); radozaprazny (draft market moves on same quantities); PatrickM (role pay premium +0.179 log points APY, 95 percent CI 0.022 to 0.336, n=306); Jun Matsui external college production dataset (thread 747720, https://www.kaggle.com/datasets/angelojun2k/nfl-bdb2027-predraft-college-features, CC BY-NC 4.0); Grinding the Mocks expected draft position dataset (thread 750297).
- Usage and availability: Gloria Mbaka "Rookie Usage" notebook; Dilip Teneti (thread 760108): acceleration-curve shape over the first 10 yards adds nothing detectable to NFL playing time beyond the 40-yard time (6,301 attempts, 510 prospects, four pre-declared hypotheses, powered for 0.21 SD).
- Low-quality or generic: Flashloon Arbitrage26 (thread 747836) posts a weighted score from combine_results (power_to_weight, burst_index, agility_score); the same account posts many generic "Suggested Reply" comments of low value across threads.

Open-sample warning from participants
- Thread 763941 (D it Dee): positions leave only about 30 to 40 players with both Combine and game data, so confidence is low; author asks if others accept low-confidence findings. No reply seen.
- Thread 764565 style: several entries rely on within-position or within-year standardisation to avoid the pooling traps listed above.

## Public notebooks

Top 20 by Most Votes (Code tab, read 2026-12-17). Slug owners are Kaggle usernames. Only the table of contents of each notebook page was readable (the rendered body is in an iframe I could not read), so approach notes come from titles, tables of contents and linked threads.

1. NFL Big Data Bowl 2027, Marilia Prata, https://www.kaggle.com/code/mpwolke/nfl-big-data-bowl-2027, 105 votes. Generic file loading and EDA (games file, pass result values, game tracking 2025, a heatmap of home score during tackles). No linkage finding in the contents.
2. Combine Tracking Audit: Speed r=0.95, Start r=0.28, Dariush Afshar, https://www.kaggle.com/code/dariushafshar/combine-tracking-audit-speed-r-0-95-start-r-0-28, 50 votes. Audit of what the tracking reproduces: official times, repeatability, number of analysable prospects, minimum detectable correlation, DL get-off worked example, change of direction, per-player join table, playing time, a "test your own metric" section, the snaps tracking cannot see, whether the draft prices tracking beyond the stopwatch, official 10-yard split vs the draft. Uses the dataset "BDB 2027 Public Enrichment: IDs, Snaps, Outcomes".
3. Kinematic Translation of Combine Sensor Dynamics, Avik Das, https://www.kaggle.com/code/avikdas567/kinematic-translation-of-combine-sensor-dynamics, 31 votes. Physics-heavy: mono-exponential sprint dynamics, curvature, jerk, COD efficiency; targets are separation, pass protection, get-off and pressure rates; gradient boosting with stratified CV; "sensor sleepers".
4. The Deceleration Weapon: WR Braking vs DB Recovery, Haydon Nazar, https://www.kaggle.com/code/haydonnazar/the-deceleration-weapon-wr-braking-vs-db-recovery, 28 votes. Mass-adjusted braking metric and DB recovery penalty with an interactive slider (see thread 753180).
5. Combine Movement to NFL Performance, Jeki Wan Taufik, https://www.kaggle.com/code/jek1wantaufik/combine-movement-to-nfl-performance, 22 votes. Long WR-focused pipeline in 66 steps: data audit, per-drill reliability, rookie separation targets, a CURL burst signal tested against the 40, leave-one-draft-class-out validation, permutation test, route adjustment, true frame-level NFL speed P90 as an outcome.
6. NFL BDB 2027 Starter: Combine to NFL, Nathan Jacob, https://www.kaggle.com/code/nathanjacob/nfl-bdb-2027-starter-combine-to-nfl, 17 votes. Starter: load all datasets, demographics, combine results, 10 Hz profiles, career success, player_play, an animated 40-yard dash and an "Ideas for Your Submission" section.
7. DB Drills Decoded: CB/S Tracking + 2024 Data Trap, Yumeko (yumekohata), https://www.kaggle.com/code/yumekohata/db-drills-decoded-cb-s-tracking-2024-data-trap, 15 votes. DB drill EDA; flags the truncated 2024 back-pedal reps and the 2025 export difference (see thread 747105).
8. NFL Scouts Storybook: Visual Experience, subhanjan33, https://www.kaggle.com/code/subhanjan33/nfl-scouts-storybook-visual-experience, 11 votes. Visual narrative notebook (title only; contents not read).
9. Football 101: A Visual Starter for BDB 2027, juanmaoliver, https://www.kaggle.com/code/juanmaoliver/football-101-a-visual-starter-for-bdb-2027, 10 votes. Visual beginner primer (title only).
10. Who Beat Their Combine? 2023-25 Rookies, Dariush Afshar, https://www.kaggle.com/code/dariushafshar/who-beat-their-combine-2023-25-rookies, 10 votes. Models of rookie outcome versus draft position, value of the Combine beyond the draft, by position group and held-out class, placebo check, team leaderboard. Uses the Public Enrichment dataset.
11. NFL BDB 2027: Beyond the 40 - OL Pass Protection, Nathan Jacob, https://www.kaggle.com/code/nathanjacob/nfl-bdb-2027-beyond-the-40-ol-pass-protection, 10 votes. OL drill features, pass-pro mirror drill, noise floor statistics, a Pass Protection Readiness Score.
12. NFL Big Data Bowl 2027, abirambharathisa, https://www.kaggle.com/code/abirambharathisa/nfl-big-data-bowl-2027, 10 votes. Not opened.
13. 40-Yard Dash vs 85-Yard TD | Animate Any Rookie, busyaprime, https://www.kaggle.com/code/busyaprime/40-yard-dash-vs-85-yard-td-animate-any-rookie, 9 votes. Animation tool (title only).
14. Bend Before Sacks: DL Combine Tracking, Kim Tae Heon (agileteam), https://www.kaggle.com/code/agileteam/bend-before-sacks-dl-combine-tracking, 9 votes. Rush signature and context model, movement as a leading indicator of pressure, size trap, edge versus interior, tracking versus stopwatch, robustness, OL negative control.
15. Combine2Gridiron: 10Hz to NFL Stardom, datascikhan, https://www.kaggle.com/code/datascikhan/combine2gridiron-10hz-nfl-stardom, 9 votes. Not opened.
16. NFL BDB 2027 Visual-Guide, chovyxu, https://www.kaggle.com/code/chovyxu/nfl-bdb-2027-visual-guide, 9 votes. Visual guide (title only).
17. Read the Combine Through Body Size, kevinpolymath, https://www.kaggle.com/code/kevinpolymath/read-the-combine-through-body-size, 8 votes. Body-size control theme (title only).
18. Before you grade game speed, karel22, https://www.kaggle.com/code/karel22/before-you-grade-game-speed, 8 votes. Cautions on using game speed as an outcome (title only; relevant to host-approved in-game speed outcomes).
19. BDB27 EDA: Combine Tracking Meets NFL Tracking, starkhushi, https://www.kaggle.com/code/starkhushi/bdb27-eda-combine-tracking-meets-nfl-tracking, 8 votes. EDA joining both trackings (title only).
20. NFL 2027 Competition, cindysun1111, https://www.kaggle.com/code/cindysun1111/nfl-2027-competition, 7 votes. Not opened.

More notebooks seen on the unsorted (Hotness) first page, with fewer than 5 votes: eillarra "first step"; chunjiangmaomao "combine to game2"; bolosea1 "Bending the Arc: Pass-Rush Bend"; nguynngkhoawedrt "WR Braking Closure Check"; okakazu "bdb-pipeline"; arunkumarpucha "What the Combine Actually Measures"; nguyencatluong "Beyond the Stopwatch 10Hz Biomechanics"; herlianto "Bend Power"; xiayunlong "Ninth, but Never Ninth"; gloriambaka "Rookie Usage"; hjmnove1314159 "Cut Efficiency Analysis"; zobi335 "Combine tracking and regular-season speed"; criptore "bdb2027-final"; mayerto "One Rep Is Not a Measurement"; parkhaeyong "Combine mechanics and separation at the throw"; zareon "The Name Swap Test for Combine Speed" (4 votes); cosimoguerra "Same Drill, Different Route"; hansamaqht "Stopwatch Against Sensor: Combine to Pressure"; harshitsama "Combine top speed vs game top speed"; papajams "What transfers from the Combine"; patrickm "NFL BDB 2027 Combine allocation price".

Vote counts are low overall (top is 105, then 50, 31). Dariush Afshar publishes an enrichment dataset ("BDB 2027 Public Enrichment: IDs, Snaps, Outcomes") that two of the top notebooks use.

## Thread index

All read unless listed under Could not read. Page numbers refer to the Most Votes sort.

Pinned
- 746316 How to Get Started + Competition's Official Discord (Addison Howard; contains a participant join-key example and a question about a starter)
- 750011 FREE Big Data Bowl Learning Resources from Accenture and Udacity (Jay Nappy) not opened
- 759621 No need to post pre-registration hashes in the forum (Addison Howard)

Page 1
- 746995 Ask for joining a Team (team, skipped)
- 750297 PSA: Open Mock Draft Dataset from Grinding the Mocks
- 747720 [External Data] Public Pre-Draft College Production Metrics (CFBD / RAS)
- 747108 combine_tracking.csv: nfl_id on BALL frames
- 764179 Youtube Video Copyright
- 746521 What about NFL Big Data Bowl 2027 - Prediction
- 746678 Pass-rush opportunities and missing metric values
- 751037 Include the free-agency role premium in the BDB submission
- 748656 PASS_RUSH_DRILL protocol, recording boundaries and film synchronization
- 767656 Five Days That Felt Like Ten Years (no content)
- 766074 Beyond The Ball: Capturing the 91% of Football Traditional Metrics Miss
- 764565 Data-quality note: dis is metres in combine_tracking, yards in game_tracking
- 747584 Dataset Row Count Discrepancies
- 753180 The Deceleration Weapon: WR Braking vs DB Recovery
- 748491 WR and TE snap coverages
- 761103 Clarification on the Sign Convention of the Acceleration (a) Variable
- 747836 [Solution Overview] Physics-Informed Combine Metrics & Multi-Factor Scoring Framework

Page 2
- 750136 Clarification: comeback-drill comparability, video linkage and route labels
- 750719 [University Track] Beyond the Stopwatch
- 750743 How to Register for the University Track?
- 751016 Clarification on Requirement 1 (null/negative findings)
- 751131 Clarification for NGS athleticism and college production score
- 751278 game_tracking covers the Combine cohort only
- 751293 Clarifications: external data list and "regular season performance"
- 750871 Issue with Data
- 751476 Clarification on the NGS score inputs and earlier datasets
- 751492 University Track Eligibility
- 751545 Combine tracking: dis smaller than x/y distance in 3-cone and shuttle
- 751575 Clarification on pass-rush pressure fields in player_play.csv
- 751739 Pre-registration timestamp (SHA-256 hashes only) (hash, not opened)
- 751165 OL PASS_RUSH_DROP: interpreting the prescribed task
- 752346 Additional cohorts for independent validation
- 751371 Clarification on 40-Yard Dash Tracking Coordinates and Timing
- 752669 Clarification of Combine tracking units and route-drill timing
- 752804 Pre-registration hash: Trench First Step (hash, not opened)
- 752809 40-yard timing and pressure-probability inputs
- 752544 Data definition questions: get_off, Combine clip start, tracking coverage, career_successes, BALL

Page 3
- 755928 Allowed Entries
- 754488 How to join the university track? (the visible answer points to 750743)
- 754304 Details for the position specific drills
- 754123 Pre-registration hashes: Launch Through Contact
- 748104 Beyond 40-Yards: 10Hz Acceleration & Longevity
- 749574 LEFT/RIGHT in Combine drill names
- 754680 Defining comparable braking and re-acceleration windows in WR/TE drills
- 752972 Pre-registration hashes for two 2026 out-of-time tests (hash, not opened)
- 753394 Pre-registration timestamp (Navyantra) (hash, not opened)
- 753536 Pre-registration hash (SHA-256) (hash, not opened)
- 754888 Pre-registered forward test: hash of my 2026 predictions (hash, not opened)
- 754889 Pre-registration hash (2026 out-of-time test) (hash, not opened)
- 754958 Combine top speed vs game top speed
- 755165 Pre-registration hash: Lateral Burst (OL wave drill)
- 755213 Pre-registration hash (hash, not opened)
- 755366 OL pressure_allowed: pass-blocking opportunities and missing values
- 757598 [Infrastructure] Signal Processing & Feature Engineering Pipeline (Open Source) (post body shows only an intro; repo link not captured)

Page 4
- 759351 Pre-registration hash (SHA-256): 2026 out-of-time test (hash, not opened)
- 759436 Pre-registration hash (SHA-256): body-size controls and a drill-specific link
- 759441 Pre-registration hash (SHA-256): size-adjusted reliability of in-game movement (hash, not opened)
- 759903 Youtube video copyright (not opened)
- 760108 My entry: what the acceleration curve doesn't add beyond the 40-yard dash
- 761357 Regular-season outcomes for Combine players: free starter script (author discloses he runs EndzoneAPI; the script needs that vendor's key)
- 761868 Pre-registration SHA-256 (hash, not opened)
- 763941 Confidence and Dealing with Limited Data
- 768007 University Track eligibility for a Spanish higher vocational student (not opened)
- 748748 Building a team (team, skipped)
- 760842 Clarification on publishing aggregate 2025 evaluation results
- 748776 Youtube video (not opened)
- 748921 Clarification on opportunity denominators, missing labels and Combine recording boundaries
- 749065 University Track eligibility for Graduate Students
- 746425 Three clarifications: finalist travel, preseason/postseason plays, word limit scope
- 748716 Does starting at AWS affect prize eligibility?
- 748725 University Track eligibility question
- 748757 WR and TE inclusion rules and unmatched player play records

Page 5
- 749298 Requirement 1: does a null result pass, and what counts as game performance?
- 750322 Are participant-run AI tools allowed to access the Competition Data?
- 759641 Can data from previous Big Data Bowl competitions be used as external data?
- 760644 Does In-Game Tracking Speed Qualify as NFL Performance for Gate 1?
- 761464 Clarification on accepted licenses for public Kaggle Notebooks
- 747086 Clarification on private cloud and AI-assisted data processing
- 747105 Data note: 2024 back-pedal reps are truncated, and 2025 combine tracking is a different export
- 748026 University Track Eligibility - Mtech Integrated Student (not read)
- 748531 Screens, help blocks and nfl_position
- 748548 sack_allowed, extended_sack_allowed and player_get_off
- 748879 Kaggle workspace - Internet on
- 749037 University Track eligibility for undergraduates outside the US (not read)
- 750871 Issue with Data
- 751131, 751293, 752463 (team), 752809 as above
- 753540 Prospects Selection
- 750096 Follow-up: remaining field definitions and specific record cases (appears also on page 7)

Page 6
- 757472 Pre-registration hashes: 2026 out-of-time test (weeks 11-17) (not read)
- 756061 Game tracking a column about 0.9 yd/s2 higher in the 2023 season
- 757018 University Track Eligibility (not read)
- 756623 Pre-registration hash (SHA-256): Indy to Sunday
- 753070 Looking for a team (team, skipped)
- 754964 Eligibility and prize payments for Russian citizens and residents (not opened)

Page 7
- 753680 Nick Emmanwori Missing Data
- 746951 Mentorship program (not opened)
- 758029 Pre-registration (SHA-256): does a Combine Turn Score help early in a DB's rookie season? (carries extensive progress updates)
- 763494 How to Get Started + Competition's Official Info (Purple Slurpees, not opened)

## Could not read

- 750011 (pinned learning resources), 763494, 746951, 768007, 754964: not opened for time; low relevance.
- 748026, 749037, 757018: University Track eligibility threads; page body did not render after repeated loads. The related answers from 750743, 751492, 748725, 749065 are above.
- 757472 (hash plan for weeks 11-17 test): page body did not render.
- 759903, 748776: Youtube threads not opened.
- Hash-only threads (751739, 752804, 752972, 753394, 753536, 754888, 754889, 755213, 759351, 759441, 761868): not opened beyond title; the host says these have no effect on judging.
- Notebook page bodies: for all notebooks only the table of contents was readable; the main text and outputs are in an iframe that the browser tool could not read. Notebooks 12, 15, 20 were not opened at all, and 8, 9, 13, 16, 17, 18, 19 were assessed from title only.
- The Data tab dictionary and the Overview and Rules pages were not part of this task and were not read; several host answers defer to them.
- Discussion vote counts and sort are as at read time; the Hotness-sorted Code page showed only 20 notebooks without scrolling further, so more than 20 may exist.

## Late find, 17 December 2026

After the writeup and its review were finished I found a public notebook with a close headline: "Speed Travels, Bend Doesn't: Corner Physics BDB27" by Aryan Solanki (strangerstranger), updated about 6 December, 1 vote. It covers edge rushers only, uses Spearman partial correlations with weight held fixed, and adds an expected pressure model and a cross-position section. I had not seen it when I fixed the design. I cite it in the writeup as concurrent work. What my entry has that it does not, as far as I read: all defensive linemen with alignment as a control, a dated pre-registration, reliability bounds on the null, a multiplicity correction, and the drill speed estimate for linemen who skip the 40. A search of the Code tab for "bend" on the same day listed more than fifteen notebooks, so judges will read many bend entries.
