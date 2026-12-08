
import pandas as pd
import networkx as nx

# Load network
edges = pd.read_csv(
    "data/raw/out.dimacs10-polblogs",
    sep=r"\s+",
    comment="%",
    header=None
)

# Create undirected graph
G = nx.from_pandas_edgelist(
    edges,
    source=0,
    target=1,
    create_using=nx.Graph()
)

# Load community assignments
nodes = pd.read_csv("data/processed/nodes.csv")

community_of = nodes.set_index("node")["community"].to_dict()

# Count internal and external connections
internal_edges = 0
external_edges = 0

community_connections = {}

for u, v in G.edges():

    community_u = community_of[u]
    community_v = community_of[v]

    if community_u == community_v:
        internal_edges += 1

        community_connections[community_u] = (
            community_connections.get(community_u, 0) + 1
        )
    else:
        external_edges += 1

# Calculate percentages
total_edges = G.number_of_edges()

internal_percentage = (internal_edges / total_edges) * 100
external_percentage = (external_edges / total_edges) * 100

print("--- Echo Chamber Analysis ---")

print("Total undirected edges:", total_edges)

print("Internal connections:", internal_edges)
print("External connections:", external_edges)

print("Internal connection percentage:",
      round(internal_percentage, 2), "%")

print("External connection percentage:",
      round(external_percentage, 2), "%")

print("\nInternal connections by community:")

for community_id, count in sorted(community_connections.items()):
    print(f"Community {community_id}: {count} connections")
