
import csv
import networkx as nx
import statistics

base_path = "data/netset_polblogs/"

# Load political labels
with open(base_path + "labels.tsv", encoding="utf-8") as file:
    labels = [int(row[0]) for row in csv.reader(file, delimiter="\t")]

# Build original directed network
G = nx.DiGraph()
G.add_nodes_from(range(len(labels)))

with open(base_path + "adjacency.tsv", encoding="utf-8") as file:
    reader = csv.reader(file, delimiter="\t")
    for row in reader:
        G.add_edge(int(row[0]), int(row[1]))

# Calculate actual same-ideology percentage
actual_same = sum(
    1 for u, v in G.edges()
    if labels[u] == labels[v]
)

actual_percentage = actual_same / G.number_of_edges() * 100

# Degree-preserving randomization
random_results = []

for i in range(100):
    H = G.copy()

    nx.algorithms.swap.directed_edge_swap(
        H,
        nswap=5 * G.number_of_edges(),
        max_tries=100 * G.number_of_edges(),
        seed=42 + i
    )

    same = sum(
        1 for u, v in H.edges()
        if labels[u] == labels[v]
    )

    percentage = same / H.number_of_edges() * 100
    random_results.append(percentage)

# Calculate statistics
average_random = statistics.mean(random_results)
std_random = statistics.stdev(random_results)

z_score = (
    (actual_percentage - average_random) / std_random
    if std_random != 0 else float("inf")
)

p_value = (
    1 + sum(x >= actual_percentage for x in random_results)
) / (len(random_results) + 1)

print("\n--- Degree-Preserving Randomization Test ---")
print("Actual same-ideology percentage:", round(actual_percentage, 2), "%")
print("Average random percentage:", round(average_random, 2), "%")
print("Random standard deviation:", round(std_random, 4))
print("Z-score:", round(z_score, 2))
print("Empirical p-value:", round(p_value, 4))
