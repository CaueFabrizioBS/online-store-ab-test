# Online store: which idea to test, and did the test work?

Work in progress.

An online store and its marketing team listed nine ideas to raise revenue. This project ranks them with the ICE and RICE frameworks, then analyzes the results of an A/B test to decide whether to stop it and pick a winner, stop it with no difference, or keep it running.

## Repository structure

```
online-store-ab-test/
├── data/              # hypotheses, orders and visits (results/ is made by the pipeline)
├── notebooks/         # the analysis
├── pipeline/          # Kedro: config and code of the pipeline
├── pyproject.toml     # tells Kedro this folder is a project
└── requirements.txt
```

---

Project developed as part of the TripleTen Data Analyst program.
