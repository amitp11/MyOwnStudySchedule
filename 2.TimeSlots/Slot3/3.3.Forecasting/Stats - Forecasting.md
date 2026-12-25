# Stats: Forecasting

Tracking file for Claude. It lives in this subject's folder. The person re-zips it with the folder before every session; Claude returns the full updated version at the end and the person overwrites this one. If it is not written here, it has not happened.

Exam pattern: Section A 2 of 4 long questions (20), Section B case study 2 questions (20), Section C 20 MCQs (40) = 80 marks.

---

## 1. Snapshot

- Exam date: Tue 19 Jan 2027
- Dedicated day: Mon 18 Jan (partial: it is also the Power BI exam day, so revision only)
- Passes done: 0 of 3
- Sessions done: 1 (Pass 1 partial)
- Last session date: Thu 24 Dec 2026
- In progress: Pass 1. M1 done (9/10), M2 done (5/10). M3 not learned: hooks were shown but he was too tired to read them, MCQ 1 asked, not answered. M3, M4, M5, Block 2 and Block 3 pending. On next turn: quick 5-10 min run through M1 and M2 weak items, then teach M3 hooks again from the start.
- Latest MCQ scores by module (/10): M1 9, M2 5, M3 ?, M4 ?, M5 ?
- Weakest modules: M2 (5/10): consistent vs unbiased vs efficient, confidence interval, CLT
- Next session: Pass 1 resumes at M3, hooks first (rotation decides the day)

### Planned sessions (the order is what counts, the dates are the plan)

|Pass|Planned date|Status|
|---|---|---|
|Pass 1|Thu 24 Dec|IN PROGRESS (M1, M2 done)|
|Pass 2|Tue 5 Jan|not done|
|Pass 3|Thu 14 Jan|not done|

---

## 2. Syllabus map (printed page numbers from the book's contents page)

|Module|Title|Starts at page|Book case study|
|---|---|---|---|
|1|Introduction to Forecasting Techniques|1|1.5 (p.57)|
|2|Data Science Inference Methods|63|2.3 (p.110)|
|3|Data Science Modelling|116|3.2 (p.154)|
|4|Statistical Thinking for Data Science and Analytics|161|4.6 (p.200)|
|5|Predictive Analytics: Basic Modelling Techniques|207|5.3 (p.236)|

---

## 3. Session log

|Session|Date|Pass|Block 1 MCQ per module (M1 / M2 / M3 / M4 / M5, each /10)|Cases taught|KartKing attention quiz (/3)|Exam questions covered|Note|
|---|---|---|---|---|---|---|---|
|1|Thu 24 Dec|1 (partial)|M1 9 / M2 5 / ? / ? / ?|none yet|none yet|none yet|Recall of Intro to BA first: ordinal right, Type I right, significant vs profitable right (after a p-value hint). M1: 8 hooks, 10 MCQs. M2: 10 MCQs, 5/10. Read the KartKing project. Stopped tired at the start of M3. KartKing used in every example; examples not in the project were marked "imagine".|

---

## 4. MCQ and vocabulary ledger (so nothing repeats in the next pass)

Claude writes short keywords, not full questions. Concepts already asked are never asked again in a later pass.

|Module|Pass|Key terms taught|MCQ concepts asked|Score /10|Missed concepts|Notes|
|---|---|---|---|---|---|---|
|M1|P1|forecasting and accuracy, model list (SMA, SES, ARIMA, NN, Croston), trend + seasonality + noise (additive vs multiplicative), deseasonalising, exponential model (growth b>1, decay 0<b<1), exponential smoothing and Holt-Winters, ARIMA p-d-q and its limits, moving average vs central MA, data cleaning in R|noise vs seasonality; additive vs multiplicative (guessed, right); SES weights recent most; ARIMA d = differencing (MISSED); ARIMA suits short-term (guessed, right); exponential decay; deseasonalising; ARIMA cannot see turning points; numbers saved as text; Croston for intermittent demand|9|ARIMA letters: d = differences (picked p)|Light mode, KartKing examples. Shaky: additive vs multiplicative and ARIMA short-term were guesses|
|M2|P1|data science (structured vs unstructured), Python and R, BI, machine learning (supervised, unsupervised, reinforcement), data manipulation and DML (hook I-U-D-R = CRUD: insert, update, delete, retrieve), statistical inference (steps and tools), parameter vs estimate (point vs interval), good estimates CUE (consistent, unbiased, efficient), Central Limit Theorem (n >= 30), confidence interval vs p-value|parameter vs estimate (MISSED); unsupervised learning; CLT shape of sample means (MISSED); consistent estimator (MISSED); reading a confidence interval of a change (MISSED); update operation; BI dashboard; define the problem first; point estimate (right); unbiased (MISSED)|5|consistent; unbiased vs efficient; CI (mixed up percentage points with p-value); CLT (first instinct right, changed)|Liked the easy ones. Point estimate now solid|
|M3|P1||||||
|M4|P1||||||
|M5|P1||||||
|M1|P2||||||
|M2|P2||||||
|M3|P2||||||
|M4|P2||||||
|M5|P2||||||
|M1|P3||||||
|M2|P3||||||
|M3|P3||||||
|M4|P3||||||
|M5|P3||||||

---

## 5. Missed concepts waiting to come back (reworded, 2 per module at most, inside the 10)

|Session|Module|Concept missed|The trap|Came back in|
|---|---|---|---|---|
|1|M1|ARIMA: d = number of differences|picked p because it comes first (p = lags, d = differences, q = error window)||
|1|M2|parameter vs estimate|a sample average is an ESTIMATE, the whole-population value is the PARAMETER|Pass 1 MCQ 9 (right)|
|1|M2|consistent / unbiased / efficient|consistent = improves with more data; unbiased = centred on the truth; efficient = tightest spread||
|1|M2|confidence interval of a change|zero outside the range = real change; percentage points are not the p-value||
|1|M2|CLT|averages of many samples form a bell shape even if the data are skewed||

---

## 6. Book case studies taught (one per module, from the PDF only)

|Module|Case (title from the book)|Pass taught|What it shows (one line)|KartKing link used|Attention quiz|Understood?|
|---|---|---|---|---|---|---|
|M1|||||||
|M2|||||||
|M3|||||||
|M4|||||||
|M5|||||||

---

## 7. Important exam questions covered (1 to 2 per module per pass, never repeated)

|ID|Question|Pass|Headings given|Memory trick given|Can he answer it? (yes / shaky)|
|---|---|---|---|---|---|
|||||||

---

## 8. Dedicated day check (day before the exam)

|Date|A /20|B /20|C /40|Total /80|Weak modules found|Fixed?|
|---|---|---|---|---|---|---|
||||||||

---

## 9. Next session: cover

Claude fills this in at the end of every session.

- Pass and date: Pass 1 continues (started Thu 24 Dec).
- Modules to watch (weak or shaky): M2 (5/10); M1 shaky guesses: additive vs multiplicative, ARIMA short-term.
- Missed concepts to bring back: ARIMA d = differences; then from M2 (2 at most per pass): consistent/unbiased/efficient and reading a confidence interval.
- Anything left unfinished: M3 (teach hooks again, then 10 MCQs), M4, M5; Block 2 (cases 1.5 p.57, 2.3 p.110, 3.2 p.154, 4.6 p.200, 5.3 p.236 with KartKing); Block 3.
- KartKing facts from the project for Forecasting: daily orders have an upward trend, weekly seasonality and festive peaks; the regression-based forecast uses a trend term, day-of-week dummies, festive dummies and a level-shift dummy from the date of the threshold change (Rs 199 to Rs 299); low, base and high scenarios for dark stores, stock and staffing; published growth forecasts differ (about 12.7% vs 40% or more a year).