# analysis/graphs.py
import networkx as nx
from pyvis.network import Network
import pandas as pd

def generate_interactive_graph(auth_df, redteam_df, node_limit=100):
    """
    Creates a NetworkX graph and saves it as HTML using PyVis.
    """
    G = nx.Graph()
    
    # Identify Compromised Computers
    red_src = set(redteam_df['src_comp'].unique()) if 'src_comp' in redteam_df.columns else set()
    
    # Use a subset of data
    subset = auth_df.head(1000)
    
    for _, row in subset.iterrows():
        if len(G.nodes) > node_limit:
            break
            
        src = row.get('src_comp')
        dest = row.get('dest_comp')
        
        if not src or not dest:
            continue
        
        # Color logic
        src_color = 'red' if src in red_src else '#97c2fc'
        dst_color = 'red' if dest in red_src else '#97c2fc'
        
        G.add_node(src, label=str(src), color=src_color, title=f"Computer: {src}")
        G.add_node(dest, label=str(dest), color=dst_color, title=f"Computer: {dest}")
        G.add_edge(src, dest)
        
    # PyVis Configuration
    net = Network(height='600px', width='100%', bgcolor='#222222', font_color='white')
    net.from_nx(G)
    
    output_path = "network_graph.html"
    net.save_graph(output_path)
    return output_path