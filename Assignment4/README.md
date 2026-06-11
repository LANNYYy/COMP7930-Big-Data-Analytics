# Assignment 4 — Recommendation Systems & PySpark MapReduce

**Course:** COMP7930 Big Data Analytics · HKBU · Spring 2023  
**Group 8:** Lan Yinting, Chang Shiman

---

## Q1 — Hybrid MOOC Recommendation System Design

Designed a complete recommendation pipeline for a MOOC platform.

### Feedback Collection Methods
- Star ratings and written reviews → user-course rating matrix
- Social media likes/dislikes
- Questionnaires for course satisfaction
- Implicit signals: clicks and course purchases

### Algorithms Implemented

| Method | Description |
|--------|-------------|
| **Cosine Similarity** (content-based) | Builds a course similarity matrix; recommends courses closest to a user's history |
| **Pearson Correlation** (collaborative filtering) | Finds similar users by correlation; predicts ratings on unseen courses |
| **Personalized PageRank** (graph-based) | Constructs a user-course transition matrix; ranks courses by PPR score from the user's seed node |
| **Hybrid** | Averages predictions across all three methods for improved robustness |

### Evaluation Metrics
- **Precision & Recall** — predictive accuracy
- **nDCG** — ranking quality
- **A/B Testing** — real-world controlled experiment
- **ROC / AUC** — classification threshold analysis

---

## Q2 — PySpark MapReduce on COVID-19 Data

Real-world data analysis using Apache Spark on the [Our World in Data COVID-19 dataset](https://ourworldindata.org/covid-deaths).

### Scripts

#### [`q2a_continent_death_count.py`](./q2a_continent_death_count.py)
Count the number of records per continent where **total deaths > 10,000**, sorted alphabetically.

```
MapReduce pattern:
  Filter  → rows with deaths > 10,000
  Map     → (continent, 1)
  Reduce  → sum counts per continent
  Sort    → alphabetical by continent
```

**Sample output:**
```
('Africa', 4)
('Asia', 23)
('Europe', 24)
('North America', 5)
('Oceania', 1)
('South America', 8)
```

#### [`q2b_country_death_rate.py`](./q2b_country_death_rate.py)
Compute **death rate = total_deaths / total_cases** for every country, rounded to 3 decimal places, sorted alphabetically.

```
MapReduce pattern:
  Map  → (country, deaths/cases)   [no reduce needed — countries are unique]
  Sort → alphabetical by country
```

**Sample output:**
```
('Afghanistan', 0.038)
('Albania', 0.011)
('Algeria', 0.025)
...
```

### Running the Scripts

```bash
pip install pyspark

python q2a_continent_death_count.py --input owid-covid-latest.txt --output output_q2a/
python q2b_country_death_rate.py    --input owid-covid-latest.txt --output output_q2b/
```
