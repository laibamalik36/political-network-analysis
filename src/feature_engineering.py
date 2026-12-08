
import csv
import networkx as nx

base_path = "data/netset_polblogs/"

# Load blog names and political labels
with open(base_path + "names.tsv", encoding="utf-8") as file:
    names = [row[0] for row in csv.reader(file, delimiter="\t")]

with open(base_path + "labels.tsv", encoding="utf-8") as file:
    labels = [int(row[0]) for row in csv.reader(file, delimiter="\t")]

# Build directed network
G = nx.DiGraph()
G.add_nodes_from(range(len(names)))

with open(base_path + "adjacency.tsv", encoding="utf-8") as file:
    reader = csv.reader(file, delimiter="\t")
    for row in reader:
        G.add_edge(int(row[0]), int(row[1]))

# Calculate network features
in_degree = dict(G.in_degree())
out_degree = dict(G.out_degree())
pagerank = nx.pagerank(G)
clustering = nx.clustering(G.to_undirected())

# Save features
output_path = "data/processed/blog_features.csv"

with open(output_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow([
        "node", "blog", "in_degree",
        "out_degree", "pagerank",
        "clustering", "label"
    ])

    for node in G.nodes():
        writer.writerow([
            node,
            names[node],
            in_degree[node],
            out_degree[node],
            pagerank[node],
            clustering[node],
            labels[node]
        ])

print("Feature engineering completed!")
print("Total blogs:", G.number_of_nodes())
print("Features calculated: 4")
print("Saved:", output_path)
