# CISC7204-Assgn02-Pair13-RevisedProjectProposal — public text edition

Full paragraph/table text extracted from the final/source DOCX, not a rewritten report. Student IDs and private UM emails removed. Original pagination, embedded charts and layout are not reproduced. Academic claims retain their source status; see README for limitations.

CISC7204  Data Science and Data Visualization

Assignment 02  –  Revised Pair Project Proposal

Project Title

Tourism Recovery and Hotel Occupancy in Macau after COVID-19

Research Question

What is the relationship between visitor arrivals and hotel occupancy rates in Macau before, during and after COVID-19?

Pair Members

Student ID

Name

[student ID removed]

He Yifei

[student ID removed]

Tang Jing

Class

G

Pair number

13

Course code

CISC7204

Course title

Data Science and Data Visualization

Coursework item

Assignment 02 (Group / 2 Pax work)

Type of work

Pair work, two members

Submission date

25 October 2026

1. Region and Domain

Region: Macau Special Administrative Region, China.

Domain: Tourism and hospitality.

We picked Macau for two reasons. First, tourism is the base of the local economy, so visitor arrivals and hotel occupancy are not a side topic here but two of the numbers the industry looks at every month. Second, almost every visitor comes from outside the city, which means the border policy changes of 2020 and 2023 appear directly in the monthly statistics instead of being mixed with domestic travel. This gives us a clear before / during / after structure inside one continuous official series.

2. Project Title and Research Question

Title: Tourism Recovery and Hotel Occupancy in Macau after COVID-19

Question: What is the relationship between visitor arrivals and hotel occupancy rates in Macau before, during and after COVID-19?

Answering the question means three separate things for us: how strong and in which direction the relationship is over the whole period, whether the same relationship still holds inside each of the three stages, and how much of the recovery in occupancy can reasonably be linked to the return of visitors rather than to other changes in the hotel supply.

3. Project Topic and Motivation

Hotels react fastest to a change in visitor volume, and occupancy rate is the indicator operators watch most closely because it decides room revenue before room price is considered. Macau recorded about 39.4 million visitor arrivals in 2019. From 18 March 2020 the border restrictions cut almost all inbound travel, monthly arrivals fell from 2.85 million in January 2020 to 11 thousand in April, and occupancy fell with them to 12.6%. Restrictions were relaxed from 1 September 2022 and lifted on 8 January 2023, and arrivals came back within months.

What makes the case worth studying is that the recovery does not mirror the collapse. In 2025 Macau received about 40.1 million visitors, slightly above 2019, but the average occupancy rate was 89.4% against 90.8% in 2019. The visitor mix also moved, so the same number of arrivals no longer means the same number of room nights. We want to describe that gap with data instead of repeating that “tourism has recovered”.

4. Datasets

All three datasets are official monthly series published by the Statistics and Census Service (DSEC) of the Macau SAR. We download the monthly tables and join them on the month, so that one row in our working file is one month.

Dataset

Fields we use

Source

1. Visitor arrivals

Total visitor arrivals, Mainland China, Hong Kong, Taiwan

DSEC

2. Hotel occupancy

Occupancy rate of guest rooms, cumulative occupancy rate, number of operating hotels

DSEC

3. Length of stay

Average length of stay of visitors, by source market

DSEC

Dataset links (DSEC):

Tourism, MICE and Gaming statistics – https://www.dsec.gov.mo/en-US/Statistic?id=4

DSEC Statistics Database (monthly time series) – https://www.dsec.gov.mo/en-US/Statistic/Database

Statistics and Census Service, Macau SAR – https://www.dsec.gov.mo

The joined file covers January 2017 to August 2026, giving 116 monthly records and 12 variables. Two cleaning points are worth recording. The period column arrives in Chinese (“2017年1月”), so it has to be converted into a real date before plotting. The last month of the source table also still shows “~” for the hotel figures because they are not published yet; we treat it as missing and drop the incomplete month rather than reading it as zero.

5. Project Purpose

Outcomes

The project lets us run the whole chain of CISC7204 on one real question: collect public data, clean and join it, choose a sensible chart, build an interactive dashboard, and then explain the result to somebody who does not read charts for a living. It also fits our own plans, since one of us is interested in hospitality and event management, where these figures are used daily, and the other wants more Python practice before the semester project.

Skills

pandas for loading, renaming, date conversion and joining the monthly series

matplotlib and seaborn for line charts, a scatter plot with a fitted line and box plots

plotly and Dash for the interactive version of the same charts, and correlation and simple linear regression for the numerical part

writing about charts in plain English, which is the part we find hardest

Knowledge

how tourism demand is measured (arrivals, overnight visitors, length of stay) and how hotel performance is measured (occupancy rate, number of establishments)

the timeline of Macau's COVID-19 border policy and its effect on inbound travel

why a rate indicator such as occupancy behaves differently from a count indicator such as arrivals, especially near a ceiling

6. Project Tasks

The work is organised in five stages. Each stage has a concrete deliverable, and a stage is only closed when the deliverable runs from the shared folder.

Stage

What we do

Deliverable

1. Data collection

Download the three DSEC monthly tables, keep the fields listed in Section 4, record the download date.

Raw Excel file

2. Data pre-processing

Rename the 12 columns, convert “年 / 月” into a date, add Year, tag each month as Pre-COVID (2017–2019), COVID (2020–2022) or Recovery (2023 onwards), treat “~” as missing.

Notebook section that produces a clean DataFrame in one run

3. Exploratory analysis

Six charts: arrivals trend, occupancy trend, arrivals against occupancy with a fitted line, visitor source over time, source share in the latest year, occupancy by stage.

Six figures, each with a one-sentence takeaway

4. Dashboard

Dash app with a year selector, two KPI cards and four figures; the selector filters every output.

Working .py file plus a screenshot

5. Interpretation

Answer the question in three paragraphs: whole period, by stage, and why the relationship is not constant. State the limitations.

Final proposal and a short talk

Guides and requirements we follow: the Module 01–05 lab notebooks for the plotting and Dash patterns, the module cheat sheets for pandas and matplotlib syntax, and the list of requirements on the Assignment 02 submission page. Everything must run from the submitted folder, so the paths are relative and the dataset travels with the code.

7. Preliminary Findings

We ran the core part of the analysis before writing this proposal, mainly to check that the joined data is usable. Monthly visitor arrivals against the hotel occupancy rate over the 116 months gives a Pearson correlation of r = 0.94, a very strong positive relationship. Figure 1 shows why: arrivals collapse in early 2020, occupancy follows within a month or two, and both series come back up together after 2023.

Figure 1. Monthly visitor arrivals in Macau, January 2017 to August 2026.

Figure 2. Visitor arrivals against hotel occupancy rate, with a fitted regression line.

Three things we notice already:

the fall and the recovery are both very steep. Between January and April 2020 monthly arrivals went from 2.85 million to about 11 thousand, and the lowest month in the whole series is July 2022 with 9,759 arrivals

the relationship is much weaker inside each stage than over the whole period (r = 0.72 before COVID, 0.77 during COVID, 0.92 in recovery). Most of the 0.94 comes from the level change between stages, so the headline number should not be read as “one more visitor always brings the same increase in occupancy”

occupancy has a ceiling. Eighteen of the 36 pre-COVID months are already above 90%, which is why the cloud of points bends at the top right in Figure 2

We are not claiming causation at this stage. The next step is a lag comparison, arrivals in one month against occupancy in the following month, to see whether the timing supports the direction we assume.

8. Criteria for Success

We will treat the project as successful when each of the following is true. We use a checklist rather than a rubric because an item here is either done or not done, and we go through it together before the submission.

Area

Characteristic of a successful deliverable

Done

Dataset

All three official DSEC series used; the joined table covers January 2017 to August 2026 with no missing month; the cleaning steps can be rerun from the notebook.

☐

Analysis

The question is answered separately for the three stages, and the gap between the overall and the within-stage correlation is explained, not hidden.

☐

Visualization

At least five charts, each with a title, labelled axes and a one-sentence takeaway. No chart without a purpose.

☐

Dashboard

The Dash app starts without error, the year selector updates all outputs, and the dashboard can be understood by someone who has not seen the notebook.

☐

Storytelling

The final answer is in plain English, the limitation is stated openly (correlation is not causation, one city, monthly data), and the two figures in Section 7 are the reference for how our other charts should read.

☐

9. Project Collaboration

This is pair work, so both members are responsible for the whole submission. Each of us uploads the proposal separately and each of us posts in the forums.

Group structure

Role

Member

What the role covers

Project coordinator

He Yifei

keeps the timeline, books the weekly meeting, confirms the final submission

Project scribe

He Yifei

writes the proposal, the meeting notes and the forum postings

Progress tracker

Tang Jing

keeps the shared folder and the to-do list up to date each week

Liaison

Tang Jing

asks the instructor or TA when a requirement is unclear, and passes the answer back

Division of work

Tang Jing ([student ID removed]): data collection from DSEC, cleaning and joining, the Python analysis in the notebook, the Dash dashboard, and checking that the code still runs from the submitted folder.

He Yifei ([student ID removed]): background reading on Macau tourism and the border policy, drafting the proposal, interpreting the results, writing the forum postings and preparing the short presentation.

Joint: choosing the topic, deciding the stage cut-offs, reviewing each other's charts, and agreeing the final wording.

Ground rules

all files go into one shared folder, with the date in the file name, and no “final_final” copies

we meet once a week, and at least once more before a deadline

whoever writes a section sends it to the other for a read before it goes into the document, and if a task cannot be finished on time we say so two days early

both of us must be able to explain every chart, not only the ones we made

the research question, the stage cut-offs and the dashboard layout need both of us to agree before they are fixed

Meeting records

Date

What we did

10 October 2026

Brainstormed topics and compared Macau tourism with two other ideas; agreed the question.

17 October 2026

Confirmed the DSEC series are monthly and complete; fixed the stage cut-offs and the columns.

22 October 2026

Reviewed the first six charts; corrected the “~” handling; agreed the dashboard layout.
