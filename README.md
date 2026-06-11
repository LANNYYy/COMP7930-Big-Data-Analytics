# COMP7930: Big Data Analytics — Assignments

> **Hong Kong Baptist University (HKBU)** · MSc Computer Science · Spring 2023

This repository contains coursework for COMP7930 *Big Data Analytics*, covering graph algorithms, distributed computing with Apache Spark, and recommendation system design.

---

## Skills & Technologies

| Area | Topics |
|------|--------|
| **Graph Algorithms** | BFS, DFS, Dijkstra's Shortest Path |
| **Link Analysis** | PageRank, Personalized PageRank (Forward Push) |
| **Distributed Computing** | Apache Spark, PySpark, MapReduce |
| **Recommendation Systems** | Collaborative Filtering, Content-Based, Hybrid Approach |
| **Similarity Metrics** | Cosine Similarity, Pearson Correlation Coefficient |
| **Data Analysis** | COVID-19 dataset processing, death rate computation |

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Apache Spark](https://img.shields.io/badge/Apache%20Spark-E25A1C?style=flat-square&logo=apachespark&logoColor=white)
![PySpark](https://img.shields.io/badge/PySpark-E25A1C?style=flat-square&logo=apachespark&logoColor=white)

---

## Assignments

### [Assignment 2](./Assignment2/) — Graph Representation & Algorithms
- Adjacency matrix and adjacency list construction
- BFS and DFS traversal on directed graphs
- Dijkstra's algorithm for shortest paths (step-by-step)
- PageRank and Personalized PageRank via the Forward Push method

### [Assignment 3](./Assignment3/) — Advanced Graph Analytics
- Extended PageRank computations with iterative Forward Push
- Residue tracking and convergence analysis

### [Assignment 4](./Assignment4/) — Recommendation Systems & PySpark
- Designed a **hybrid MOOC course recommendation system** combining:
  - Cosine Similarity (content-based filtering)
  - Pearson Correlation Coefficient (collaborative filtering)
  - Personalized PageRank (graph-based ranking)
- Evaluated with Precision/Recall, nDCG, A/B Testing, and ROC/AUC
- Implemented **MapReduce jobs in PySpark** on a real COVID-19 dataset:
  - [`q2a_continent_death_count.py`](./Assignment4/q2a_continent_death_count.py) — count high-mortality events by continent
  - [`q2b_country_death_rate.py`](./Assignment4/q2b_country_death_rate.py) — compute death rate per country

---

## Running the PySpark Scripts

```bash
pip install pyspark

# Q2a: Count continents with deaths > 10,000
python Assignment4/q2a_continent_death_count.py --input /path/to/owid-covid-latest.txt --output /path/to/output/

# Q2b: Death rate by country
python Assignment4/q2b_country_death_rate.py --input /path/to/owid-covid-latest.txt --output /path/to/output/
```

Dataset: [Our World in Data — COVID-19](https://ourworldindata.org/covid-deaths)

---

## Repository Structure

```
Assignment/
├── Assignment2/
│   ├── README.md
│   ├── Assignment2-question.pdf
│   ├── Assignment2-answer.pdf
│   └── Assignment2-solutions.pdf
├── Assignment3/
│   ├── README.md
│   └── Assignment3-answer.pdf
├── Assignment4/
│   ├── README.md
│   ├── q2a_continent_death_count.py
│   ├── q2b_country_death_rate.py
│   └── Assignment4-answer.pdf
└── PySpark-Installation.pdf
```

---

*Answers are personal submissions for academic reference only.*
