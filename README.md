
# Echo Chambers and Political Polarization Analysis

## Project Overview
This project analyzes political echo chambers and polarization in an online network of political blogs.

It investigates whether political blogs are more likely to connect with other blogs that share the same political ideology (Liberal or Conservative).

The project uses network analysis, community detection, data visualization, and statistical testing to study ideological connections.

## Objectives
- Analyze the structure of the political blog network.
- Identify communities using community detection.
- Study connections between Liberal and Conservative blogs.
- Measure same-ideology and cross-ideology connections.
- Test whether ideological connections are stronger than random expectations.
- Visualize and interpret the results.

## Dataset
**Dataset:** Political Blogs Network (NetSet)

The dataset contains:
- 1,490 political blogs
- 19,025 directed connections
- 758 Liberal blogs
- 732 Conservative blogs

Dataset files:
- `adjacency.tsv`: Network connections.
- `names.tsv`: Blog names.
- `labels.tsv`: Political ideology labels.
- `names_labels.tsv`: Political label categories.

## Technologies Used
- Python
- NetworkX
- Matplotlib
- CSV module
- Statistics module

## Methodology
1. Data loading and preprocessing.
2. Network construction and analysis.
3. Community detection using Louvain algorithm.
4. Political ideology mapping.
5. Same-ideology and cross-ideology connection analysis.
6. Random label permutation test.
7. Degree-preserving network randomization.
8. Results visualization and statistical analysis.

## Key Findings
- 91.15% of connections are between blogs sharing the same ideology.
- 8.85% of connections are between blogs with different ideologies.
- Random label permutation produced an average of 49.98% same-ideology connections.
- Degree-preserving randomization produced an average of 51.14%.

These findings indicate strong ideological homophily in the analyzed political blog network.

## Project Structure
```text
Echo_Chambers_Project/
│
├── data/
│   ├── raw/
│   ├── netset_polblogs/
│   └── processed/
│
├── src/
├── outputs/
│   ├── figures/
│   └── results/
│
├── notebooks/
├── tests/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## How to Run
1. Clone or download the project.
2. Create and activate a Python virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the analysis scripts from the project root directory.

## Limitations
- The dataset represents a historical political blog network from around 2005.
- Political labels may not perfectly represent every blog's ideology.
- Statistical randomization results depend on the selected null model and number of random trials.
- Network connections indicate linking patterns, not necessarily readers' actual beliefs or exposure.

## Conclusion
The analysis identifies a strong tendency for political blogs to connect with blogs sharing the same ideological category. This provides structural evidence of ideological homophily in the historical political blog network.
