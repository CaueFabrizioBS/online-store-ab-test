# Online store: which idea to test, and did the test work?

[![Open the notebook](https://img.shields.io/badge/Open_the_notebook-nbviewer-F37626?logo=jupyter&logoColor=white)](https://nbviewer.org/github/CaueFabrizioBS/online-store-ab-test/blob/main/notebooks/ab_test_analysis.ipynb)
[![See the pipeline](https://img.shields.io/badge/See_the_pipeline-Kedro--Viz-FFC900?logo=kedro&logoColor=black)](https://cauefabriziobs.github.io/online-store-ab-test/)

An online store and its marketing team listed nine ideas to raise revenue. This project ranks them with the ICE and RICE frameworks, and then analyzes an A/B test that ran in August 2019 to decide if it should be stopped, and which group won.

The analysis is done in a Jupyter notebook. The same steps are also built as a Kedro pipeline, with SQL (DuckDB) for the data preparation and the cumulative metrics.

## What I found

- **B is the winner, and it's because of conversion.** Group B had 16% more orders per visit than group A (p = 0.011), and 19% more without the anomalies (p = 0.007).
- **There's no evidence of a difference in order size.** B's average order looked 28% higher, but almost all of that came from one order of 19,920 USD. Without the anomalies, the test finds no difference (p = 0.82).
- **Each visit of B brought about 15% more revenue** (2.83 against 2.46 USD, without the anomalies).
- **The subscription form should be tested next.** It's first with RICE (112 points, twice the second idea), because it gets to every user. The birthday discount is first with ICE, but falls to 5th because it reaches very few people.

![Relative difference in cumulative conversion](images/conversion_b_vs_a.png)

B goes ahead of A in the first week and stays there until the end, with or without the anomalies.

**Decision:** stop the test and consider group B the leader. Before the next test, check how users are split between the groups: 58 of them ended up in both.

## What the notebook does

1. **Loading and preparing the data:** checks missing values, duplicates, the period and the size of the groups, and removes the orders of the 58 users who were in both groups.
2. **Which ideas should be tested first?** ICE and RICE rankings, a chart of how each idea moves from one ranking to the other, and a value × effort matrix.
3. **What do the cumulative results show?** Cumulative revenue, average order size and conversion by group, and the relative difference of B compared with A.
4. **Which users and orders are out of the curve?** Orders per user and order values, the 95th and 99th percentiles, and the users with anomalies.
5. **Are the differences real?** Mann-Whitney tests for conversion and order size, with raw and filtered data, and the revenue per visit.

![Value and effort of each idea](images/value_effort_matrix.png)

## The Kedro pipeline

The notebook is where the analysis is explained. The Kedro pipeline runs the same steps as code that can be repeated with one command, and saves the final tables in `data/results`.

| Pipeline | What it does |
|---|---|
| `data_processing` | Removes the users who were in both groups (SQL) |
| `prioritization` | ICE and RICE scores and rankings |
| `cumulative` | Daily totals and cumulative metrics by group (SQL with window functions) |
| `anomalies` | Users above the 99th percentile in orders per user or order value |
| `statistical_tests` | Mann-Whitney tests with raw and filtered data, and revenue per visit |

The **See the pipeline** button opens Kedro-Viz, a map of the whole pipeline where you can click each step to see its code and data.

## Where SQL comes in

The data comes in CSV files, so there's no database to connect to. DuckDB reads a pandas table as if it were a SQL table, which lets the queries run inside the pipeline. For example, the users who bought in both groups:

```sql
SELECT visitorId
FROM orders
GROUP BY visitorId
HAVING COUNT(DISTINCT "group") > 1
```

The cumulative metrics use a window function, which adds the values day after day inside each group:

```sql
SUM(orders) OVER (PARTITION BY "group" ORDER BY date) AS orders
```

## How to run it

```
pip install -r requirements.txt
kedro run
kedro viz run
```

`kedro run` runs all the steps and `kedro viz run` opens the pipeline map in the browser.

To see the analysis, open `notebooks/ab_test_analysis.ipynb` and run all the cells.

## Repository structure

```
online-store-ab-test/
├── data/              # hypotheses, orders and visits (results/ is made by the pipeline)
├── notebooks/         # the analysis
├── pipeline/          # Kedro: config and code of the pipeline
├── docs/              # Kedro-Viz page shown by the button
├── images/            # README images
├── pyproject.toml     # tells Kedro this folder is a project
└── requirements.txt
```

## Tools

Python (pandas, NumPy, SciPy, matplotlib), Jupyter, SQL (DuckDB), Kedro and Kedro-Viz.

---

Project developed as part of the TripleTen Data Analyst program.
