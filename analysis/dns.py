# analysis/dns.py
# import pandas as pd

# def analyze_dns_anomalies(dns_df):
#     """
#     Analyzes DNS logs to find suspicious domain lookups.
#     """
#     if dns_df is None or dns_df.empty:
#         return None, None

#     # 1. Top Resolved Domains (Most popular - likely benign)
#     # LANL DNS columns: time, src, dst_domain
#     # We assume the 3rd column is the domain (dst)
    
#     top_domains = dns_df['dst'].value_counts().head(10).reset_index()
#     top_domains.columns = ['domain', 'lookup_count']
    
#     # 2. Suspicious "Rare" Domains
#     # Domains visited by ONLY 1 computer often indicate C2 (Command & Control)
#     domain_counts = dns_df.groupby('dst')['src'].nunique()
#     rare_domains = domain_counts[domain_counts == 1].index
    
#     # Filter original DF for these rare domains to see WHO visited them
#     suspicious_lookups = dns_df[dns_df['dst'].isin(rare_domains)]
    
#     # Count who visits rare domains the most
#     infected_candidates = suspicious_lookups['src'].value_counts().head(10).reset_index()
#     infected_candidates.columns = ['src_computer', 'unique_rare_domains_visited']
    
#     return top_domains, infected_candidates



# analysis/dns.py
import pandas as pd
import streamlit as st

def analyze_dns_anomalies(dns_df):
    """
    Identifies rare domains (potential C2) and infected hosts.
    Includes robust column mapping and names matching app.py expectations.
    """
    if dns_df is None or dns_df.empty:
        return None, None

    df = dns_df.copy()

    # --- 1. SMART COLUMN MAPPING ---
    col_map = {
        'source': 'src', 'src_comp': 'src', 'computer': 'src',
        'destination': 'dst', 'domain': 'dst', 'resolved_domain': 'dst', 'query': 'dst'
    }
    df = df.rename(columns=col_map)

    # Fallback to LANL standard positions if names aren't found
    if 'dst' not in df.columns and len(df.columns) >= 3:
        df.rename(columns={df.columns[2]: 'dst'}, inplace=True)
    if 'src' not in df.columns and len(df.columns) >= 2:
        df.rename(columns={df.columns[1]: 'src'}, inplace=True)

    # --- 2. FINAL VALIDATION ---
    if 'dst' not in df.columns or 'src' not in df.columns:
        return None, None

    # --- 3. ANALYSIS ---
    
    # A. Top Suspicious Domains
    top_domains = df['dst'].value_counts().head(10).reset_index()
    top_domains.columns = ['domain', 'visit_count']

    # B. Potential Infected Hosts (Connecting to Rare Domains)
    # 1. Calculate how many UNIQUE computers visit each domain
    domain_popularity = df.groupby('dst')['src'].nunique()
    
    # 2. Filter for "Rare" domains (visited by < 3 unique computers)
    rare_domains = domain_popularity[domain_popularity < 3].index
    
    # 3. Find which computers visit these rare domains the most
    infected_candidates = df[df['dst'].isin(rare_domains)]['src'].value_counts().head(10).reset_index()
    
    # --- CRITICAL FIX: Match the exact names in your app.py error ---
    infected_candidates.columns = ['src_computer', 'unique_rare_domains_visited']

    return top_domains, infected_candidates