# analysis/process.py
import pandas as pd

def analyze_process_anomalies(proc_df):
    """
    Analyzes Process logs to find anomalous execution patterns.
    """
    if proc_df is None or proc_df.empty:
        return None, None

    # LANL Proc columns: time, user, computer, process_name, start/end
    
    # 1. High Process Volume (Potential Script/Malware Execution)
    # Count how many processes a user started
    proc_counts = proc_df[proc_df['event_type'] == 'Start']['user'].value_counts().head(10).reset_index()
    proc_counts.columns = ['user', 'processes_started']
    
    # 2. Rare Process Detection
    # Processes that appear very infrequently network-wide (Potential custom malware)
    process_rarity = proc_df['process_name'].value_counts()
    rare_procs = process_rarity[process_rarity < 5].index # Processes seen less than 5 times
    
    # Find computers running these rare processes
    rare_executions = proc_df[proc_df['process_name'].isin(rare_procs)]
    suspicious_computers = rare_executions['computer'].value_counts().head(10).reset_index()
    suspicious_computers.columns = ['computer', 'rare_processes_run']
    
    return proc_counts, suspicious_computers