# analysis/traffic.py
# import pandas as pd

# def analyze_traffic_anomalies(flows_df):
#     """
#     Identifies top bandwidth users and port scanners from flows data.
#     """
#     if flows_df is None or flows_df.empty:
#         return None, None

#     # --- CRITICAL FIX START ---
#     # The 'byte_count' column might be loaded as text (strings) if the file has headers
#     # or corrupted lines. We must force it to be numeric before doing math.
    
#     # 1. Convert byte_count to numbers. 
#     # 'errors=coerce' turns text/garbage into NaN (Not a Number).
#     # .fillna(0) turns those NaNs into 0 so they don't break the sum.
#     flows_df['byte_count'] = pd.to_numeric(flows_df['byte_count'], errors='coerce').fillna(0)
    
#     # 2. Ensure ports are treated consistently (optional but good for stability)
#     # We drop rows where Source Computer is missing (NaN)
#     flows_df = flows_df.dropna(subset=['src'])
#     # --- CRITICAL FIX END ---

#     # 1. Top Data Exfiltration Risk (Highest Byte Count)
#     # Group by Source and sum Byte Count
#     top_talkers = flows_df.groupby('src')['byte_count'].sum().sort_values(ascending=False).head(10).reset_index()
    
#     # 2. Port Scanners (Highest Count of Unique Destination Ports)
#     # Group by Source and count unique Destination Ports
#     scanners = flows_df.groupby('src')['dst_port'].nunique().sort_values(ascending=False).head(10).reset_index()
#     scanners.columns = ['src', 'unique_ports_scanned']
    
#     return top_talkers, scanners



# analysis/traffic.py
import pandas as pd
import streamlit as st

def analyze_traffic_anomalies(flows_df):
    """
    Identifies top bandwidth users and port scanners.
    Includes robust column mapping to prevent KeyErrors.
    """
    if flows_df is None or flows_df.empty:
        return None, None

    # Work on a copy to avoid affecting the main session state
    df = flows_df.copy()

    # --- 1. SMART COLUMN MAPPING (The Fix) ---
    # We need: 'src', 'dst_port', 'byte_count'
    # Map common variations to standard names
    col_map = {
        'source': 'src', 'src_comp': 'src', 'source_computer': 'src',
        'destination_port': 'dst_port', 'dest_port': 'dst_port', 'dport': 'dst_port',
        'byte_count': 'byte_count', 'bytes': 'byte_count', 'octets': 'byte_count'
    }
    df = df.rename(columns=col_map)

    # --- Fallback Strategy ---
    # If 'dst_port' is STILL missing, assume standard LANL column positions.
    # Standard format: time, duration, src, src_port, dst, dst_port, protocol, packet_count, byte_count
    
    if 'dst_port' not in df.columns:
        # Check if we have enough columns to guess by index
        if len(df.columns) >= 6:
            # Assume 6th column (Index 5) is dst_port
            df.rename(columns={df.columns[5]: 'dst_port'}, inplace=True)
            
    if 'src' not in df.columns and len(df.columns) >= 3:
        # Assume 3rd column (Index 2) is src
        df.rename(columns={df.columns[2]: 'src'}, inplace=True)

    if 'byte_count' not in df.columns and len(df.columns) >= 9:
        # Assume 9th column (Index 8) is byte_count
        df.rename(columns={df.columns[8]: 'byte_count'}, inplace=True)

    # --- 2. FINAL VALIDATION ---
    required = ['src', 'byte_count', 'dst_port']
    missing = [c for c in required if c not in df.columns]
    
    if missing:
        # If we still can't find them, show the actual columns to help debug
        st.error(f"❌ Traffic Error: Could not find columns {missing}. "
                 f"Available columns are: {list(df.columns)}")
        return None, None

    # --- 3. DATA CLEANING ---
    # Ensure byte_count is numeric (fixes the "sum" error from before)
    df['byte_count'] = pd.to_numeric(df['byte_count'], errors='coerce').fillna(0)

    # --- 4. ANALYSIS ---
    # Top Talkers: Group by Source, Sum Bytes
    top_talkers = df.groupby('src')['byte_count'].sum().sort_values(ascending=False).head(10).reset_index()

    # Port Scanners: Group by Source, Count Unique Destination Ports
    # (This is where your error was happening)
    scanners = df.groupby('src')['dst_port'].nunique().sort_values(ascending=False).head(10).reset_index()
    scanners.columns = ['src', 'unique_ports_scanned']

    return top_talkers, scanners