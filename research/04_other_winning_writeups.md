# Winning writeups from other judged analytics competitions

Scope: what I could actually open on 2026-12-17. Each entry is marked "read in full", "skimmed" or "only summary seen". Where a field says "not seen", the page did not show it. Observations are about the source; "Patterns" and "Things that read badly" at the end are my own synthesis and are labelled as such.

Access note: Medium (Cloudflare challenge, 403) and slideshare would not load. I did not try to get around either. Most NFL 1st and Future, Punt Analytics, Sloan, CSAS and SMT winning papers are not published on the pages I could reach, so for those I only have winner lists, rules and abstracts.

---

## A. Entries I read (text available)

### A1. Pass Evaluation in Women's Olympic Hockey (Big Data Cup 2022)
- Authors: Robyn Ritchie, Alon Harell, Phil Shreeves (Simon Fraser University)
- Competition and year: Stathletes / CANSSI Big Data Cup, 2022 (Olympic women's hockey tracking and event data)
- Result: an SFU news item (seen as a search snippet, not opened) says Ritchie and Shreeves, with Harell, won the Open category. The paper itself does not state a placement.
- URL: https://arxiv.org/abs/2205.13678 (PDF https://arxiv.org/pdf/2205.13678.pdf); code https://github.com/picagrad/Big-Data-Cup-2022 (README title there is "Pass Analysis in Olympic Women's Ice Hockey")
- Read status: read in full except the math derivations in section III, which I skimmed. Read abstract, intro, data section, headings, figure captions, summary and reference list from extracted PDF text.
- Opening move: the abstract's first sentence says passing on power plays is central to moving the team toward a goal; the second says the paper uses event and tracking data from the 2022 Olympic elimination games to evaluate passing and risk-reward behaviour. The question is in the first two sentences. The introduction then lists what the model will compute (interception probability, ice control, shot potential).
- Structure (in order): Abstract; I. Introduction; II. Data Preparation; III. The Math Behind the Pass (A Motion Modelling, B Rink Control, C Probabilistic Passing, D Scoring Probability); IV. The Pass Evaluation Model (A Passing Metrics, B Passing Analysis); V. Summary; References. IEEE-style two-column layout, 10 numbered figures.
- Device worth noting: section III follows one real pass (Finland vs Switzerland, bronze medal game, 16 Feb 2022, which led to a goal) through every step, so each formula is attached to a picture of one play.
- How results are stated: sample size is given plainly (289 passes after filtering). Findings are mostly shown as a four-quadrant plot (risk against reward) with named quadrants (best, conservative, aggressive, worst). I did not see effect sizes or intervals in the parts I read.
- Limitations: no separate section. The Summary closes with a paragraph saying small sample size heavily affects player rankings, parameters could be tuned with player heights and skating speeds, and puck movement does not model boards. It names next steps.
- Figures: rink diagrams with arrows and colour maps (dark red for control), one worked example reused; captions explain what each colour means.
- Tone: academic "we", third-person framing of players, defined terms, no jokes. Practical sentence for coaches in the Summary.
- References: author-year in text, alphabetical list at the end; short list (physics and movement-model papers, Gaussian process text).

### A2. This Isn't a Stretch: Quantifying Ball Acquisition Proficiency to Evaluate Fielders on Assisted Put-Outs (SMT Data Challenge 2023, graduate division)
- Authors: README names repository owner Daniel Hocevar; the UTSPAN post (seen as a search snippet) names David Awosoga, Daniel Hocevar, Jaden Majumdar, Aaron White.
- Competition and year: SMT (SportsMEDIA Technology) Data Challenge 2023, presented at the CMSAC conference
- Result: graduate division winner (per the University of Toronto sports analytics post and the README)
- URL: https://github.com/danielhocevar/SMT-Baseball-2023 (Project.pdf in repo; code, result CSVs, slides, animation GIFs, recorded talk link)
- Read status: read in full except the methodology math (skimmed). Text extracted from Project.pdf.
- Opening move: abstract states that tracking improved fielder measurement, that first basemen are hard to evaluate, and that over 80 percent of a first baseman's defensive touches are catches. The introduction opens with a short scene: bottom of the eighth, two-run lead, a 5-4-3 double play that was not routine. The question arrives after about a paragraph of scene.
- Structure (in order): Abstract; Introduction; Data; Methodology; Results shown as tables and figures (a ranking table of Catches Above Average); Discussion; Conclusion; Future Work; Acknowledgements; Appendix; References. Table 1 in the introduction shows the share of touches by position, which justifies the question with data. Figure captions interpret the figure ("xCR decreases as the ellipsoid center gets further from first base, which aligns with common schools of thought").
- How results are stated: new metric names with plain definitions (Expected Catch Rate, Catches Above Average = sum of catch outcome minus expected catch rate). Two example players each with 22 throws are described in words: one caught a 38 percent throw but is not top-ranked because the other throws were above 96 percent; the other missed throws at 70, 90 and 95 percent and is penalised. No intervals seen.
- Limitations: Discussion says robust quantitative analysis needs more multi-season data than they had, then runs simplified checks (discrimination and independence from meta-analytics, compared against Fielding Percentage and Outs Above Average). Future Work states a key assumption openly (first baseman stationary when receiving) and says the metric does not extend to other bases without changes.
- Figure style: distribution plots comparing the new metric against existing ones; tables with ranks.
- Tone: academic "we", some wit in the introduction ("seem to" ad infinitum in rundowns), defined acronyms.
- References: numbered, mostly web pages (MLB glossary, Baseball Savant, SABR) each with "Accessed: 2023-08-26" dates.
- Competition format note (from a search result about the SMT challenge, not opened): participants share code on GitHub, write a 2,000-word paper and build an interactive interface.

### A3. Bayesian space-time models for expected possession added value (Big Data Cup 2021 winners, Hockey-Graphs post)
- Authors: Tyrel Stokes, Brendan Kumagai, Mikael Nahabedian, Thibaud Chatel
- Competition and year: Big Data Cup 2021 (Chatel's own post says the team won "the big prize"; no ranking details)
- URL: https://hockey-graphs.com/2021/07/06/bayesian-space-time-models-for-expected-possession-added-value-part-1-of-2/ ; announcement at https://thibaudchatel.substack.com/p/big-data-cup-2021-project
- Read status: read in full via a fetch summary (not a raw page read), so details on headings and tone come from that summary. The substack page is a two-line announcement.
- Opening move: first lines say hockey rewards good decisions made quickly and that players must link plays into scoring-chance sequences. Reaches the problem in two sentences.
- Structure: Introduction; Methods in five numbered steps (how sequences develop; how the next event is chosen; how space, time and context evolve; value of a sequence at a moment; how much value an event contributes); Conclusion; Bibliography. Part 1 of 2 of a longer writeup.
- How results are stated: worked examples with decimals (a single pass adds about 0.07 expected goals to a possession), averages next to rare extremes, uncertainty shown as a histogram of simulated outcomes rather than formal intervals.
- Limitations: scope stated early (even strength, offensive sequences from entry to shot or whistle, offence only); shortcuts explained; edge cases get a separate model; computational cost and approximation of the fitting method acknowledged.
- Figures: numbered, captioned rink heat maps, flowcharts, simulation plots; italic notes tell the reader how to read a figure.
- Tone: "we", plain with analogies ("time machine"), rhetorical questions. Reader-friendly blog voice with equations.
- References: author-year in text, alphabetical bibliography with titles in quotation marks and URLs. Duplicate and run-on entries noted in the source.

### A4. 1st Place Winner's Blog, Kaggle 2021 Data Science and Machine Learning Survey (Kaggle ML and DS Survey Challenge)
- Authors: Shivam Bansal and KunHao Yeh ("Team H2O")
- Competition and year: Kaggle 2021 Data Science and Machine Learning Survey Challenge; blog dated 4 Jan 2022
- Result: 1st place (per the title of the post)
- URL: https://h2o.ai/blog/2022/1st-place-winners-blog-kaggle-2021-data-science-and-machine-learning-survey/ (full notebook "Data Science in 2021: Adaptation or Adoption" is linked from it; I did not open it)
- Read status: read via fetch summary of the blog post (not the notebook).
- Opening move: introduces the survey (25,973 responses from more than 60 countries) before the question. A five-bullet "Key takeaways" box sits first.
- Structure: Key takeaways; Introduction; Motivation: Data Science Adoption (Maturity) in 2021; Our Approach; Key Elements of Our Solution; Our Top Tips on Writing an Effective Data Storytelling Report.
- How results are stated: headline numbers up front; proportions loose ("about a quarter", "2 in 5"); a "moderate positive" correlation with an innovation index with no coefficient shown; single proxy (models in production) stands for maturity.
- Limitations: no section. The summary I saw notes the self-selected sample, simple-average index with no justification of weights, and proxy measures as gaps that a reader would have to supply.
- Figures: bubble charts with consistent red-high blue-low colour, a plant-growth metaphor for adoption stages (seedling to ripening), a flow diagram.
- Tone: enthusiastic, mixes "we" and "I", promotional, some typos.
- References: links to the Kaggle challenge pages and internal wiki; peer organisations named without links.

### A5. Gemma Vision (Gemma 3n Impact Challenge, 1st place Overall Track)
- Author: Tommaso Giovannini
- Competition and year: Google, The Gemma 3n Impact Challenge on Kaggle; writeup dated 7 Aug 2025
- Result: First Place, Overall Track, plus the Google AI Edge Prize
- URL: https://www.kaggle.com/competitions/google-gemma-3n-hackathon/writeups/gemma-vision
- Read status: read in full.
- Opening move: section "Motivation" states two problems with flagship models for blind users (needs connectivity, privacy of images) in the first paragraph, then says the app focuses on essential tasks such as navigation and shopping.
- Structure: Motivation; Solution Approach; Development Process (a list of eight challenges, then one subsection per challenge: downloading the model, Google AI Edge implementation, improving inference speeds, positioning the camera, the controller, TalkBack and VoiceOver integration, improving text recognition, making the app more accessible); then project links, licence (CC BY 4.0) and a Kaggle-generated citation line.
- How results are stated: engineering numbers, in prose. Example: a simple prompt went from 50 seconds to 5 seconds after the camera preview was removed (stated as about a 10 times slowdown). No intervals or comparison tables.
- Limitations: stated as things that did not work and what replaced them: Gemma 2B text recognition "questionable at best", so on-device ML Kit OCR was added; model download can fail on poor connections.
- Figures: not visible in the text extraction (the page has an embedded video). Cannot comment.
- Tone: first person, direct, story-driven, names the blind brother who tested it, shows dead ends (IP camera, ESP32, scroll ring) before the decision.
- References: no reference list; a Kaggle auto citation line.

### A6. Vite Vere Offline (Gemma 3n Impact Challenge, 2nd place Overall Track)
- Author: Guido Marangoni
- Result: Second Place, Overall Track
- URL: https://www.kaggle.com/competitions/google-gemma-3n-hackathon/writeups/vite-vere-offline
- Read status: read in full.
- Opening: "What it Does" paragraph in the first lines; mission statement; emoji bullets for features.
- Structure: What it Does; Key Features; Why Choose; Technical Writeup (Project Goal, Technical Architecture, Component Breakdown, How Gemma 3n Was Used, Challenges Overcome, Why These Technical Choices Were Right, Conclusion); links.
- Results: no measured results seen; claims are qualitative.
- Limitations: a one-line scope note that the app does not replace parents or organisations; challenges listed with solutions.
- Tone: marketing voice, checkmark and emoji lists. Used here mainly as a contrast with A5.

### A7. Helix Investigator (Vibe Code with Gemini 3 Pro in AI Studio hackathon, "Winner, Overall Track")
- Author: Diego Martin Moreno
- Competition and year: Google DeepMind and Kaggle, Dec 2025; writeup dated 12 Dec 2025
- URL: https://www.kaggle.com/competitions/gemini-3/writeups/new-writeup-1765118392840
- Read status: read in full (short).
- Content: title, tagline, one-paragraph pitch, five emoji-headed feature bullets, "Impact" sentence. About 200 words. No measured result, no limitations, no references.
- Why it is here: it shows how short a winning hackathon writeup can be when a demo app does the persuading. Not a model for an analytics writeup that has to convince on evidence.

---

## B. Entries where only a summary, abstract or rules page was seen

| Item | What I saw | Status |
|---|---|---|
| NFL 1st and Future Analytics Competition, 2019 punt play (winners Alex Wainger, Halla Yang) | NFL past-winners page: they "used NFL data to propose rule changes that could reduce punt-play injuries." A search summary of an NFL article says Wainger proposed removing the rule that holds the kicking team on the line until the punt. Their submissions were not found. | only summary seen |
| NFL 1st and Future Analytics Competition, 2020 lower-limb injury (winners Ben Jenkins, Steve Jenkins, Denver) | NFL past-winners page and search summaries: analysed factors behind lower-limb injuries with machine learning and new visualisations of player movement; one NFL piece (via search summary) says abrupt changes in speed were a key driver. Their writeup was not found. A Medium post by a non-winning team (honourable mention, unofficial) exists at https://medium.com/sports-analytics/do-synthetic-fields-cause-higher-injury-rates-9d74271539b but returned 403, so unread. | only summary seen |
| Kaggle NFL punt play analytics 2018, John Miller (H2O) | H2O blog by Rafael Coss describes the process qualitatively (collision types and locations; flow chart of concussion plays; animations from video; scenarios of highest harm) and says the NFL accepted his recommendation of expanding prohibited contact for 2019. Original writeup not opened. | only summary seen |
| Big Data Cup 2022 undergraduate winner "RIPP: Holistic Player Evaluation with Region-Based Isolated Player Performance" (Baron, Hocevar, Malik, White) | U of T sports analytics page names the winners and links a talk video; no written report linked. | only summary seen |
| Big Data Cup later winners (Stathletes page): student category Sean Boyd, "Quantifying Off-Puck Player Positioning: A Physics-Driven Model Using Voronoi Tessellations"; open category Bhanu Sharma, "The power play advantage: Data-driven insights for game-changing strategies" | Titles and videos only, year not stated on the page. | only summary seen |
| SMT Data Challenge 2024 undergraduate winner "The Snell Tool" (Venkatesh, Sarian, Kinikar) | Dartmouth news: pull-the-pitcher model with several XGBoost models and a public web tool (snelltool.com); paper not linked. | only summary seen |
| SMT Data Challenge 2025 winner, Timothy Millar, "The Cognitive Clock Score (CCS) Framework: Measuring Player Cognition during the Pre-Acquisition Phase" | SMT trade-press article: first place over finalists from UC San Diego, Guelph and Toronto, presented in Durham; paper not linked, UI at cognitiveclock.com; judging criteria not stated. | only summary seen |
| CSAS 2025 data challenge | statds.org: winners Yonsei Blues (high school/undergraduate, "Optimizing Batting Orders: Monte Carlo Game Simulation Based on Batter Swing Clustering") and Reese Mullen, Boston University (graduate, "The Effect Of Injuries On Bat Speed"). Papers not linked. A fetch of the challenge page (challenge.html) listed the rubric: originality, applicability, appropriateness of methods, and how well findings are communicated "through both written text and visualizations". Format: PDF report up to 3,000 words with no author names on the first page, documented code with a README. (Note: one search snippet and the fetched winners page disagree on which division Mullen is in; I report the fetched page.) | only summary seen |
| Sloan Sports Analytics Conference research paper competition | Rules page: judged on novelty, academic rigor, reproducibility, application; finalists also on interest and impact; abstract under 500 words with Introduction, Methods, Results, Conclusion, "Results must describe actual findings, not promised ones", at most two tables or figures combined; open-source data link required. 2025 winner abstract (Uribe, Sanders, Ehrlich, Reade, Singleton) on penalty kick location opens with a base rate (penalty kicks about once in four matches; 7.6 percent of 2023-24 EPL goals) then states the question and a direct conclusion ("significant and substantial evidence ..."). Another 2025 abstract (Jenkins, "Causal Impact of Offensive Linemen on Pass Plays") opens with the method and the gap in prior work (correlation, not cause). Full papers were not on the pages I could reach. I could not retrieve "Ghosting", "Expected Possession Value" or "Going Deep" in a form I could read. | only summary seen (abstracts and rules) |
| WiDS Datathon winners | WiDS 2026 page lists winners and one-line lessons (ensembling, feature engineering, tracking the right metric, reliability of probability estimates, physics-grounded features, monotonicity). Writeups are on Kaggle and not linked from the page. | only summary seen |
| Kaggle Chronicles: 15 Years of Competitions, Community and Data Science Innovation (Team BIERBINGKA, Meta Kaggle Hackathon; Kevin Bonisch, Leandro Losaria) | arXiv 2511.06304: long book-style paper (about 13,000 words extracted), created for the Meta Kaggle Hackathon; I read the abstract and scanned headings only. Abstract states the data, method (trend analysis over millions of kernels and threads) and headline findings in plain terms and mentions a companion video and Kaggle writeup. Placement in the hackathon not found. | skimmed |
| Gemini 3 hackathon winners (50 listed by an unofficial analysis page, https://adrianwwwang.github.io/Kaggle_Google_deepmind_winner_analysis/gemini3_winners_analysis.html) | That page's own claims: 40 of 50 solo, 12 developer tools, 12 health and science, 37 submitted in the last two days. I did not verify these. | only summary seen |

---

## C. Could not read

- Medium: "Do Synthetic Fields Cause Higher Injury Rates?" (403 behind a bot check, not bypassed).
- Slideshare decks "Minimizing NFL concussions on punt blocks" and "NFL injury final deck" (page failed to load).
- Winning 1st and Future 2019 and 2020 submissions themselves (Wainger, Yang, the Jenkins pair): no public text found.
- NFL.com articles on the 2019 and 2020 winners (server errors).
- Sloan full papers (download links not reachable in readable form); "Wide Open Spaces" page held no abstract text.
- Kaggle "Measuring Progress Toward AGI" hackathon winners page (404 on /winners; the discussion page did not render body text).
- CDP Unlocking Climate Solutions, Kaggle March Machine Learning Mania, Kaggle ML and DS Survey Challenge winners other than 2021: no winners list found.
- The Meta Kaggle Hackathon winners list: not found; I do not know whether Kaggle Chronicles placed.
- CSAS 2025 winning papers and the SMT 2024 and 2025 winning papers: not linked from the pages I opened.
- Kaggle 2021 survey notebook "Data Science in 2021: Adaptation or Adoption": not opened.

Count of competitions touched: NFL 1st and Future (2019, 2020), Kaggle NFL punt analytics, Stathletes Big Data Cup (2021, 2022 and later), SMT Data Challenge (2023, 2024, 2025), CSAS, Sloan, Kaggle ML and DS Survey Challenge, Meta Kaggle Hackathon, Gemma 3n Impact Challenge, Gemini 3 Pro hackathon, WiDS. That is 12 competitions or series, but only 7 writeups were read as text (A1 to A7); the rest are summaries. Treat the patterns below as grounded in few full texts.

---

## D. Patterns worth copying (my synthesis; each tied to something observed)

1. Put the question in the first two sentences. Ritchie et al. say passing on power plays matters and then state the data and evaluation task immediately; the Sloan penalty-kick abstract states a base rate and the question inside four sentences.
2. Justify the question with one number, not a literature tour. The SMT 2023 winner uses a table showing first basemen receive 81.89 percent of their touches as thrown-ball catches, which is the reason the whole paper exists. The penalty-kick abstract uses "7.6 percent of EPL goals".
3. Follow one real play from start to finish. Ritchie et al. use one bronze medal game pass for every method step; the SMT paper uses one famous double play. A single play ties formulas to pictures and fits a short word limit.
4. Name each new metric and define it in a single sentence with its formula in words (Catches Above Average is the sum of actual catch minus expected catch). Judges can quote it.
5. Say what the metric does that existing ones do not, using a named comparison. The SMT paper compares its spread to Fielding Percentage and Outs Above Average and gives one play where the existing metric gives no credit.
6. State scope and assumptions before results, as the Hockey-Graphs post does (even strength only, offence only). It shortens the limitations section because the reader already knows the boundary.
7. Put limitations in concrete, bounded form: sample size (289 passes), the assumption that could be wrong (first baseman stationary), and what extra data would fix it. Both academic winners did this in two or three sentences near the end.
8. Use captions that interpret. SMT captions say what the pattern means ("which aligns with common schools of thought"); Ritchie captions explain the colour scale and the quadrant meanings.
9. Translate the result for the user of the analysis. Ritchie et al. close with how coaches would use the plots with film study; the penalty-kick abstract states the behavioural conclusion in one line. The CSAS rubric explicitly scores "applicability" and "how well findings were communicated", and the Sloan rubric scores "application".
10. Make it checkable. Sloan requires an open-source data link and scores reproducibility; CSAS asks for a documented code folder with a README; the SMT winner shipped Rmd code, result CSVs, slides and animations. Link the repository and notebook in the first screen.

Extra, less certain: Gemma Vision shows that a first-person account of dead ends before the chosen design is persuasive for builds; for an analytics piece, a short "what I tried and dropped" line (one sentence per dropped approach) could carry the same credibility.

## E. Things that read badly (observed, plus my judgment)

1. Leaderboard-only or announcement-only results. The substack post on the Big Data Cup 2021 win says the team won and nothing else; the Stathletes page lists winners with titles and videos only. A reader cannot learn what the finding was.
2. Feature and tool lists in place of findings. Vite Vere Offline and Helix Investigator are emoji bullet lists of components and technology choices with no measured result. Fine for an app demo, weak for an analytics judge.
3. Loose quantities and unquantified comparisons. The 2021 survey winner post uses "about 1/4th", "moderate positive" correlation with no coefficient, "significantly higher" with no test, and gives the index formula as an image only.
4. Missing limitations. The same post has no limitations section; a reader has to supply the self-selection and proxy issues. (From the summary I saw; I did not read the notebook.)
5. Unexplained weighting or proxies. A simple average of components with no reason given.
6. Sloppy copy editing in a competitive writeup: the same survey post has spelling slips; the Hockey-Graphs post has a duplicated reference and a wrong figure reference. Small, but judges notice.
7. Promotional framing in an evidence piece (company plugs, "revolutionary", "unprecedented" in hackathon posts).
8. Methods dumped before the reader knows the question. The Kaggle Chronicles paper is about 13,000 words; far beyond a 2,000-word limit and I could not tell the headline finding without the abstract.
9. Claims about winners that cannot be checked. The unofficial Gemini 3 analysis page states patterns (solo builders dominate, late submissions) but I could not verify them; and non-winning entries I did not see, so I cannot say what weaker analytics entries looked like beyond these examples.
10. Results shown only as a video or interactive tool (SMT 2024 Snell Tool, SMT 2025 cognitiveclock.com, Big Data Cup talks). If the written paper is not linked, the work is hard to cite or learn from.

---

## F. Reference list

1. Ritchie, R., Harell, A., Shreeves, P. (2022). Pass Evaluation in Women's Olympic Hockey. Big Data Cup 2022 (Stathletes / CANSSI). https://arxiv.org/abs/2205.13678
2. Hocevar, D. et al. (2023). This Isn't a Stretch: Quantifying Ball Acquisition Proficiency to Evaluate Fielders on Assisted Put-Outs. SMT Data Challenge 2023, graduate division. https://github.com/danielhocevar/SMT-Baseball-2023
3. Stokes, T., Kumagai, B., Nahabedian, M., Chatel, T. (2021). Bayesian space-time models for expected possession added value, part 1 of 2. Big Data Cup 2021. https://hockey-graphs.com/2021/07/06/bayesian-space-time-models-for-expected-possession-added-value-part-1-of-2/
4. Bansal, S., Yeh, K. (2022). 1st Place Winner's Blog, Kaggle 2021 Data Science and Machine Learning Survey. Kaggle survey challenge. https://h2o.ai/blog/2022/1st-place-winners-blog-kaggle-2021-data-science-and-machine-learning-survey/
5. Giovannini, T. (2025). Gemma Vision. Google, The Gemma 3n Impact Challenge. https://www.kaggle.com/competitions/google-gemma-3n-hackathon/writeups/gemma-vision
6. Marangoni, G. (2025). Vite Vere offline, Empowering independence with Gemma 3n. Gemma 3n Impact Challenge. https://www.kaggle.com/competitions/google-gemma-3n-hackathon/writeups/vite-vere-offline
7. Martin Moreno, D. (2025). Helix Investigator. Vibe Code with Gemini 3 Pro in AI Studio. https://www.kaggle.com/competitions/gemini-3/writeups/new-writeup-1765118392840
8. Bonisch, K., Losaria, L. (2025). Kaggle Chronicles: 15 Years of Competitions, Community and Data Science Innovation. Meta Kaggle Hackathon. https://arxiv.org/abs/2511.06304
9. Uribe, A., Sanders, S., Ehrlich, J., Reade, J., Singleton, C. (2025). Do Behavioral Considerations Cloud Penalty-Kick Location Optimization in Professional Soccer. MIT Sloan Sports Analytics Conference research paper (abstract only). https://www.sloansportsconference.com/research-papers/do-behavioral-considerations-cloud-penalty-kick-location-optimization-in-professional-soccer-game-theory-empirical-testing-using-polynomial-regression-and-ml-gradient-boosting
10. Jenkins, B. (2025). Causal Impact of Offensive Linemen on Pass Plays. MIT Sloan Sports Analytics Conference research paper (abstract only). https://www.sloansportsconference.com/research-papers/causal-impact-of-offensive-linemen-on-pass-plays
11. MIT Sloan Sports Analytics Conference. Research Paper Competition rules. https://sloansportsconference.com/research-paper-competition
12. Connecticut Sports Analytics Symposium. 2025 Data Challenge page and winners. https://statds.org/events/csas2025/ and https://statds.org/events/csas2025/challenge.html
13. NFL. 1st and Future past winners. https://www.nfl.com/causes/1st-and-future/past-winners
14. Coss, R. (2020). The Super Bowl and data science: changing the NFL with the power of machine learning. H2O.ai blog (secondary summary of John Miller's Kaggle NFL work). https://h2o.ai/blog/2020/the-super-bowl-and-data-science-changing-the-nfl-with-the-power-of-machine-learning
15. SMT (2025). Australian PhD candidate wins 2025 SMT Data Challenge (trade press report). https://www.sportsvideo.org/2025/12/05/australian-phd-candidate-wins-2025-smt-data-challenge-with-model-for-measuring-defensive-cognition-in-baseball/
16. Dartmouth QSS (2024). Dartmouth and UMass Amherst students shine at 2024 SMT Data Challenge undergraduate division. https://qss.dartmouth.edu/news/2024/12/dartmouth-and-umass-amherst-students-shine-2024-smt-data-challenge-undergraduate
17. Stathletes. Big Data Cup past winners. https://stathletes.com/big-data-cup
18. WiDS Worldwide (2026). 2026 WiDS Worldwide Global Datathon winners announced. https://www.widsworldwide.org/get-inspired/blog/2026-wids-worldwide-global-datathon-winners-announced/
19. University of Toronto Sports Analytics (2022). 2022 Big Data Cup (RIPP winner post). https://sportsanalytics.sa.utoronto.ca/?p=660
