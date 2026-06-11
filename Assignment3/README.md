# Assignment 3 — Advanced Graph Analytics

**Course:** COMP7930 Big Data Analytics · HKBU · Spring 2023

## Topics Covered

### Q1 — Graph Representation & Storage
Adjacency matrix and adjacency list construction for a directed graph.

### Q2 — BFS & DFS Traversal
Traversal order analysis from source node 1 on a multi-level directed graph.

### Q3 — Dijkstra's Shortest Path Algorithm
Step-by-step shortest path computation on a weighted directed graph (6 nodes), showing updated distances and paths after each node visit.

### Q4 — PageRank & Personalized PageRank (Forward Push)
- **Standard PageRank:** iteratively computed over 3 rounds with α = 0.4, tracking residue per node
- **Personalized PageRank:** anchored to source node 1, same parameters — demonstrates how PPR concentrates rank near a seed node vs. global PageRank

## Key Concepts
- Forward Push approximation for PageRank
- Convergence behaviour and residue tracking
- Difference between global and personalized random walk models
