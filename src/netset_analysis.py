import csv
import networkx as nx

file_path = "data/netset_polblogs/adjacency.tsv"

G = nx.DiGraph()

with open(file_path, encoding="utf-8") as file:
    reader = csv.reader(file, delimiter="\t")

    for row in reader:
        source = int(row[0])
        target = int(row[1])

        G.add_edge(source, target)

print("NetSet Network Analysis")
print("-----------------------")

print("Total Nodes:", G.number_of_nodes())
print("Total Connections:", G.number_of_edges())
print("Is Directed:", nx.is_directed(G))

all_names = list(csv.reader(
    open("data/netset_polblogs/names.tsv", encoding="utf-8"),
    delimiter="\t"
))

all_labels = list(csv.reader(
    open("data/netset_polblogs/labels.tsv", encoding="utf-8"),
    delimiter="\t"
))

print("\nDataset Verification")
print("--------------------")

print("Names:", len(all_names))
print("Labels:", len(all_labels))
print("Graph Nodes:", G.number_of_nodes())

print("Missing Nodes:", len(all_names) - G.number_of_nodes())
print("Label Categories:", {row[0] for row in all_labels})

edge_nodes = set()

with open("data/netset_polblogs/adjacency.tsv", encoding="utf-8") as file:
    reader = csv.reader(file, delimiter="\t")

    for row in reader:
        edge_nodes.add(int(row[0]))
        edge_nodes.add(int(row[1]))

print("\nNode ID Verification")
print("--------------------")
print("Minimum Node ID:", min(edge_nodes))
print("Maximum Node ID:", max(edge_nodes))
print("Unique IDs in adjacency:", len(edge_nodes))

outside_ids = edge_nodes - set(range(1490))
print("IDs outside names range:", len(outside_ids))

missing_ids = set(range(1490)) - edge_nodes
print("Missing IDs:", len(missing_ids))
print("First 15 missing IDs:", sorted(missing_ids)[:15])

names = [
    row[0]
    for row in csv.reader(
        open("data/netset_polblogs/names.tsv", encoding="utf-8"),
        delimiter="\t"
    )
]

print("\nSample Node ID Mapping")

for node_id in [0, 1, 22, 54, 100]:
    print(node_id, "->", names[node_id])