# import pandas as pd
# import networkx as nx
# import matplotlib.pyplot as plt

# # Load original network
# edges = pd.read_csv(
#     "data/raw/out.dimacs10-polblogs",
#     sep=r"\s+",
#     comment="%",
#     header=None
# )

# G = nx.from_pandas_edgelist(
#     edges,
#     source=0,
#     target=1
# )

# # Load community assignments
# nodes = pd.read_csv("data/processed/nodes.csv")

# # Create color mapping
# communities = nodes.set_index("node")["community"]

# node_colors = [
#     communities[node] for node in G.nodes()
# ]

# # Layout
# pos = nx.spring_layout(G, seed=42)

# # Draw graph
# plt.figure(figsize=(14, 10))

# nx.draw_networkx(
#     G,
#     pos,
#     node_color=node_colors,
#     cmap=plt.cm.tab20,
#     node_size=25,
#     with_labels=False,
#     edge_color="gray",
#     alpha=0.7
# )

# plt.title("Political Blogs - Community Detection")
# plt.axis("off")

# # Save graph
# plt.savefig(
#     "outputs/figures/community_network.png",
#     dpi=300,
#     bbox_inches="tight"
# )

# plt.show()

# print("Community visualization saved successfully!")

import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

# Load network
edges = pd.read_csv(
    "data/raw/out.dimacs10-polblogs",
    sep=r"\s+",
    comment="%",
    header=None
)

G = nx.from_pandas_edgelist(
    edges,
    source=0,
    target=1
)

# Load community assignments
nodes = pd.read_csv("data/processed/nodes.csv")

communities = nodes.set_index("node")["community"]

# Get community sizes
community_sizes = nodes["community"].value_counts().sort_index()

# Assign colors
cmap = plt.get_cmap("tab20", len(community_sizes))

node_colors = [
    cmap(communities[node])
    for node in G.nodes()
]

# Calculate layout
pos = nx.spring_layout(G, seed=42)

# Draw graph
plt.figure(figsize=(16, 12))

nx.draw_networkx_edges(
    G,
    pos,
    alpha=0.08,
    width=0.4
)

nx.draw_networkx_nodes(
    G,
    pos,
    node_color=node_colors,
    node_size=22,
    alpha=0.9
)

# Create legend
legend_items = [
    Patch(
        color=cmap(i),
        label=f"Community {i}: {community_sizes[i]} blogs"
    )
    for i in community_sizes.index
]

plt.legend(
    handles=legend_items,
    title="Detected Communities",
    loc="upper left",
    bbox_to_anchor=(1, 1)
)

plt.title("Political Blogs Network - Louvain Community Detection")
plt.axis("off")

plt.tight_layout()

plt.savefig(
    "outputs/figures/community_network.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Improved visualization saved successfully!")