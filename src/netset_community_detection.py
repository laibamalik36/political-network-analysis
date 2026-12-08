
import csv
import networkx as nx
import matplotlib.pyplot as plt
import os

base = "data/netset_polblogs/"

# Load all blogs
with open(base + "names.tsv", encoding="utf-8") as file:
    names = [row[0] for row in csv.reader(file, delimiter="\t")]

# Build undirected graph for community detection
G = nx.Graph()
G.add_nodes_from(range(len(names)))

with open(base + "adjacency.tsv", encoding="utf-8") as file:
    for row in csv.reader(file, delimiter="\t"):
        G.add_edge(int(row[0]), int(row[1]))

# Detect communities
communities = nx.community.louvain_communities(
    G, seed=42
)

modularity = nx.community.modularity(G, communities)

print("Total Blogs:", G.number_of_nodes())
print("Total Connections:", G.number_of_edges())
print("Communities detected:", len(communities))
print("Modularity:", round(modularity, 4))

# Save community assignments
os.makedirs("data/processed", exist_ok=True)
os.makedirs("outputs/figures", exist_ok=True)

community_map = {}

for community_id, community in enumerate(communities):
    for node in community:
        community_map[node] = community_id

with open(
    "data/processed/netset_communities.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:
    writer = csv.writer(file)
    writer.writerow(["node", "blog", "community"])

    for node in G.nodes():
        writer.writerow([
            node, names[node], community_map[node]
        ])

# Visualize communities
plt.figure(figsize=(14, 10))

pos = nx.spring_layout(
    G, seed=42, k=0.15, iterations=30
)

nx.draw_networkx_nodes(
    G, pos,
    node_color=[community_map[n] for n in G.nodes()],
    cmap=plt.cm.tab20,
    node_size=12
)

nx.draw_networkx_edges(
    G, pos,
    alpha=0.08,
    width=0.3,
    arrows=False
)

plt.title("NetSet Political Blogs - Louvain Communities")
plt.axis("off")
plt.tight_layout()

plt.savefig(
    "outputs/figures/netset_community_network.png",
    dpi=300
)

plt.close()

print("Community detection completed!")
print("Saved: data/processed/netset_communities.csv")
print("Saved: outputs/figures/netset_community_network.png")
