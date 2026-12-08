import csv
import networkx as nx

base_path = "data/netset_polblogs/"

# Load political labels
with open(base_path + "labels.tsv", encoding="utf-8") as file:
    labels = [int(row[0]) for row in csv.reader(file, delimiter="\t")]

# Create graph
G = nx.DiGraph()

# Add all 1490 blogs, including isolated blogs
G.add_nodes_from(range(len(labels)))

# Load connections
with open(base_path + "adjacency.tsv", encoding="utf-8") as file:
    reader = csv.reader(file, delimiter="\t")

    for row in reader:
        source = int(row[0])
        target = int(row[1])
        G.add_edge(source, target)

# Count political connections
liberal_to_liberal = 0
conservative_to_conservative = 0
liberal_to_conservative = 0
conservative_to_liberal = 0

for source, target in G.edges():

    source_label = labels[source]
    target_label = labels[target]

    if source_label == 0 and target_label == 0:
        liberal_to_liberal += 1

    elif source_label == 1 and target_label == 1:
        conservative_to_conservative += 1

    elif source_label == 0 and target_label == 1:
        liberal_to_conservative += 1

    else:
        conservative_to_liberal += 1

print("\n--- Political Echo Chamber Analysis ---")

print("Total Blogs:", G.number_of_nodes())
print("Total Connections:", G.number_of_edges())

print("\nPolitical Connections:")

print("Liberal -> Liberal:", liberal_to_liberal)
print("Conservative -> Conservative:", conservative_to_conservative)
print("Liberal -> Conservative:", liberal_to_conservative)
print("Conservative -> Liberal:", conservative_to_liberal)

same = liberal_to_liberal + conservative_to_conservative
cross = liberal_to_conservative + conservative_to_liberal

print("\n--- Summary ---")

print("Same-ideology connections:", same)
print("Cross-ideology connections:", cross)

print("Same-ideology percentage:",
      round((same / G.number_of_edges()) * 100, 2), "%")

print("Cross-ideology percentage:",
      round((cross / G.number_of_edges()) * 100, 2), "%")