import pandas as pd
import networkx as nx
from networkx.algorithms import community

# Load dataset
edges = pd.read_csv(
    "data/raw/out.dimacs10-polblogs",
    sep=r"\s+",
    comment="%",
    header=None
)

# Create graph
G = nx.from_pandas_edgelist(
    edges,
    source=0,
    target=1,
    create_using=nx.DiGraph()
)

# Convert to undirected graph
G = G.to_undirected()

# Apply Louvain algorithm
communities = community.louvain_communities(
    G,
    seed=42
)

# Calculate modularity
modularity = community.modularity(G, communities)

# Display results
print("Total Communities:", len(communities))
print("Modularity Score:", round(modularity, 4))

# Display community sizes
sizes = sorted(
    [len(c) for c in communities],
    reverse=True
)

print("\nCommunity Sizes:")
for i, size in enumerate(sizes, start=1):
    print(f"Community {i}: {size} blogs")

# Save community assignments
results = []

for community_id, members in enumerate(communities):
    for node in members:
        results.append({
            "node": node,
            "community": community_id
        })

df = pd.DataFrame(results)
df.to_csv("data/processed/nodes.csv", index=False)

print("\nCommunity assignments saved successfully!")