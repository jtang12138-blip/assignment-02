# Assignment 02 — Tourism Recovery and Hotel Occupancy in Macau

Tang Jing and He Yifei · CISC7204 · Pair proposal and preliminary analysis

## Research question
What is the relationship between visitor arrivals and hotel occupancy rates in Macau before, during and after COVID-19?

## Actual implementation and results
All supplied notebook code and the Dash application are included. The notebook converts monthly dates, tags Pre-COVID/COVID/Recovery, plots trends, a fitted scatter, visitor-source charts and stage boxplots. Saved analysis reports 116 monthly observations (January 2017–August 2026) and overall Pearson r=0.941768. Seven saved PNG outputs are exported to Figures/. These are existing notebook outputs, not newly invented experiments.

The Dash app has a year selector, two KPI cards and four charts. Its charts use all years through the selected year; cards/pie use the final month of that year. The filename says Pair08 while the proposal says Pair13; this historical inconsistency is retained and disclosed. The proposal's within-stage claims are not independently validated by the provided notebook. Proposed work is not described as finished.

## Source and methodology
Monthly DSEC tourism/hotel data, pandas/NumPy cleaning, Matplotlib/Seaborn EDA, Pearson correlation, Plotly/Dash dashboard and OLS trendline. See DATA_ACQUISITION.md for exact columns and placement. No redistribution licence for the original spreadsheets is invented.

## Reproduce
Install Python, then from repository root:
```bat
py -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m jupyterlab
```
Obtain data.xlsx as documented. Open the notebook under Notebooks/ and set its working directory to repository root before Run All Cells (see DATA_ACQUISITION.md).

Dashboard, from repository root:
```bat
python Source_Code/CISC7204-Assgn02-Pair08-RevisedProjectProposal_macau_dashboard.py
```
Open the localhost URL printed by Dash (normally http://127.0.0.1:8050). End-to-end dashboard operation is not verified in this preparation.

## Limitations, contribution and learning
Correlation is not causation; pooled stages can inflate the headline association. Incomplete latest-year coverage, missing values and monthly/cumulative definitions need care. The original proposal contains assigned division-of-work claims, which are historical proposal statements rather than independent proof of every member's completed work. This repository showcases pair work and does not infer new personal technical contributions from a filename. The work demonstrates progression from a question and proposal to descriptive charts and a dashboard implementation; individual learning statements require personal confirmation.

Reports/ contains full privacy-redacted text editions of the revised proposal and notebook-output document. The source spreadsheets are deliberately excluded with reasons, not silently dropped. Figures retain their original saved plotting content; no new statistical conclusions are asserted.
