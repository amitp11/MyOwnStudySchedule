# MBA Stats

## Dashboard

|Subject|Exam|Passes (of 3)|Scores M1-M5 (/10)|Resume at|
|---|---|---|---|---|
|Strategic|14 Jan|0 (Pass 1 Block 1 done)|7, 6, 8, 5, 9|Block 2|
|Intro to BA|23 Jan|0 (Pass 1 partial)|8, 9, 5, -, -|M4|
|Forecasting|19 Jan|0 (Pass 1 partial)|9, 5, -, -, -|M3 hooks|
|Power BI|18 Jan|0 (Pass 1 partial)|10, 10, -, -, -|M3 hooks|
|Supervised Learning|22 Jan|0|-|Pass 1 start|
|Professional Ethics|31 Jan|0|-|after 23 Jan|

Last logged: Power BI (30 Dec). **Next in rotation: Supervised Learning.** Rule agreed 30 Dec: strict rotation, and pass rounds (every subject finishes Pass N before any subject starts Pass N+1).

## Strategic Management (last: 19 Dec)

**Resume:** quick run of Block 1 and weak items, then Block 2 (all 5 cases) and Block 3. Do not repeat M1-M5 MCQs. PDF text extracts with pdftotext (PDF page = printed page + 7; the five cases are at printed pages 30, 103, 157, 189, 244; PDF page 257 has no text and was not looked at).  
**Weakest:** M4, then M2. He confuses near-identical frameworks.  
**Not yet taught (Pass 2):** 3.5 (size, age, market, industry); 4.2.2, 4.2.3, strategic canvas, six paths, three tiers of non-customers, pioneer/migrator/settler, four hurdles, simulations; 5.4-5.6 (Balanced Scorecard depth, measuring performance, strategic controls).  
**Never quiz:** premise, implementation, special alert or surveillance control (not in the book).

**Taught:**

- M1: business policy, 4 components, 7 stages, intended/emergent/realised strategy (Avon), corporate governance, stakeholders, 3 strategy levels, 4 international strategies, vision/mission, goals/objectives, SMART, CSR (Carroll, Friedman, Sec 135), Triple Bottom Line
- M2: competitive intelligence, PESTLE variants, Five Forces and complementors, industry life cycle, strategic group, VUCA, value chain, Resource-Based View, VRIO, scenarios, SWOT/TOWS
- M3: 4 corporate strategies, Ansoff, integration, diversification, Strickland, BCG, GE nine-cell, Porter generics, experience curve, mergers, acquisition, gig economy, retrenchment forms
- M4: 4 industry structures, life cycle and shakeout, turnaround (8 types, Dell), five attacks, defensive moves, Blue vs Red Ocean, Four Actions, viability test (Canon), game theory
- M5: technology categories, open-source, machine learning, robotics, supply chain forecasting and JIT, big data tools, resource reallocation, MIS/ERP, BI, dashboards, Balanced Scorecard, environmental scanning

**Asked (do not repeat):**

- M1: order of 4 components; formulation vs implementation; alignment vs adaptability; realised strategy; PESTLE as external tool; corporate governance; global strategy; vision vs mission; Carroll pyramid order; TBL (Elkington)
- M2: PESTLE letters; complementors; rivalry intensity; substitutes; VUCA remedies; primary activity; VRIO "O"; TOWS S+T; competitive intelligence; strategic group
- M3: stability; Ansoff diversification; BCG cash cow; Porter generics; backward integration; Strickland quadrant; experience curve; retrenchment; conglomerate merger; BCG vs GE
- M4: oligopoly; maturity; flank attack; divestment; blue ocean; ERRC; operational turnaround; cost reduction; game theory; blue ocean viability test
- M5: blockchain vs IoT; Balanced Scorecard learning and growth; open-source benefits; qualitative forecasting; backward integration; robotics disadvantage; digital dashboard; MongoDB; resource reallocation; IoT benefit

**Missed (bring back reworded, 2 per module):**

- M1: formulation = effectiveness, implementation = efficiency; emergent (from practice) vs realised (what gets executed); global (centralised) vs international (exporting)
- M2: slow growth raises rivalry; substitutes cap prices; primary vs support activities; CI covers more than competitors
- M3: Porter generics are cost leadership, differentiation, focus (diversification is Ansoff); conglomerate = unrelated businesses
- M4 (priority first two): ERRC has Raise, no Retain; divestment sells some, liquidation all. Then flank vs frontal; von Neumann = game theory; viability test = utility, price, cost, adoption
- M5: blockchain (distributed transactions) vs IoT (connected sensors)

## Intro to BA (last: 22 Dec)

**Resume:** 5-10 min run of M1-M3 (M3 first), then M4 from the start, M5, Block 2, Block 3.  
**Taught (M1):** BA definition, gather-prepare-analyse-visualise, warehouse vs lake, batch vs stream, NOIR, mean/median/mode, spread, skew, correlation vs causation, visualisation. Tools (1.5) not taught.

**Asked (do not repeat):**

- M1: ordinal, ratio, data lake, stream processing, preparation step, median with outlier, standard deviation, correlation vs causation, positive skew, nominal
- M2: stratified, convenience, systematic, snowball, quota, cluster, interval estimate, sampling error, confidence level, consistency
- M3: null hypothesis, p-value decision, Type I, Type II, one-tailed, fail to reject, ANOVA, chi-square, meaning of alpha, significant result

**Missed:** M1: ordinal vs nominal; median with outlier. M2: interval vs point estimate. M3 (priority first two): null hypothesis; chi-square; then Type I, alpha, significant is not the same as profitable.

## Forecasting (last: 24 Dec)

**Resume:** quick run of M1 and M2 weak items, then M3 hooks from the start (MCQ 1 was asked, not answered), M4, M5, Block 2, Block 3.  
**Taught:** M1: forecast accuracy; SMA, SES, ARIMA, NN, Croston; trend, seasonality, noise; additive vs multiplicative; deseasonalising; exponential growth/decay; Holt-Winters; ARIMA p-d-q and limits; central moving average; cleaning in R. M2: structured vs unstructured data; Python, R, BI; supervised, unsupervised, reinforcement; DML; inference; parameter vs estimate; consistent, unbiased, efficient; Central Limit Theorem; confidence interval vs p-value.

**Asked (do not repeat):**

- M1: noise vs seasonality; additive vs multiplicative; SES weights; ARIMA d; ARIMA short-term; exponential decay; deseasonalising; ARIMA turning points; numbers saved as text; Croston
- M2: parameter vs estimate; unsupervised learning; CLT; consistent estimator; confidence interval of a change; update operation; BI dashboard; define the problem first; point estimate; unbiased

**Missed:** M1: ARIMA d = differences (p = lags, q = error window). M2: consistent (improves with more data), unbiased (centred on truth), efficient (tightest spread); CI excluding zero = real change, points are not the p-value; CLT: sample averages form a bell shape.  
**Shaky guesses:** additive vs multiplicative, ARIMA short-term.  
**Recall 30 Dec:** ARIMA d, parameter vs estimate, CI excluding zero: all right after a short refresher (CUE and CLT not re-asked).

**KartKing facts:** upward daily-order trend, weekly seasonality, festive peaks; regression forecast with trend, day-of-week, festive and level-shift dummies (threshold change); low/base/high scenarios for dark stores, stock, staffing; published growth forecasts differ (about 12.7% vs 40% or more a year).

## Power BI (last: 30 Dec)

**Resume:** quick run of M1 and M2 key points, then M3 hooks from the start (R Programming), M4, M5, Block 2, Block 3.  
**Book:** 257 pages, text extracts everywhere; only p.2 (title page) has little text. Modules: I Data Analytics Basics for Everyone; II Analysing Data with Excel; III R Programming; IV Basics for Data Science; V Analysing and Visualising Data with Power BI.

**Taught:** M1: modern data ecosystem and the 3 Vs; structured, semi-structured, unstructured; Hadoop; cloud (scalability, pay-as-you-go); analyst role; surveys and observation; scraping vs crawling vs API; visualisation and know your audience. M2: spreadsheets; Excel Ribbon, workbook vs worksheet; data quality, cleaning, privacy vs security; missing, inconsistent, duplicate data; mean, median, mode; AutoFilter (Data tab) and sorting; pivot tables.  
**Not taught yet:** 1.2.2 survey design, 1.3.3-1.3.4, 1.4 case study; 2.2.3, 2.5.3 Excel charts, 2.6.2 multiple criteria, 2.7.2 pivot steps in depth, 2.8 case study.

**Asked (do not repeat):**

- M1: semi-structured (JSON); cloud benefits; semi-structured source; API; analyst first responsibility; Hadoop; observation; know your audience; visualisation definition; the 3 Vs
- M2: workbook; inconsistent data; median with outlier; privacy vs security; Filter tab; pivot table; cause of quality problems; missing data; why remove duplicates; median of an even count

**Missed:** none (M1 10, M2 10). One M1 answer was a guess between two options (observation), right.  
**Cases taught:** none. **Exam questions covered:** none. **Mock:** none.  
**KartKing hook:** the dashboard, data cleaning and communicating findings (from the project).