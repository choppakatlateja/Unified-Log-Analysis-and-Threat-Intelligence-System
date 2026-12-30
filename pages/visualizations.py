# # pages/visualizations.py
# import streamlit as st
# import pandas as pd
# from analysis.rules import detect_suspicious_computers, correlate_with_red_team

# def show_page(auth_df: pd.DataFrame, redteam_df: pd.DataFrame):
#     """Renders the descriptive visualizations page."""
#     st.header("Phase 1: Descriptive Analytics & Rule-Based Detections")

#     # --- Sidebar for this page's settings ---
#     st.sidebar.header("Detection Settings")
#     failure_threshold = st.sidebar.slider(
#         'Failed Login Threshold',
#         min_value=5, max_value=100, value=20, step=5,
#         help="A source computer with more than this many failed logins will be flagged."
#     )

#     # --- Analysis for this page ---
#     suspicious_comps, sus_counts = detect_suspicious_computers(auth_df, failure_threshold)
#     detections = correlate_with_red_team(redteam_df, suspicious_comps)

#     # --- Page Content ---
#     st.subheader("High-Level Overview")
#     col1, col2, col3 = st.columns(3)
#     col1.metric("Total Auth Events", f"{len(auth_df):,}")
#     col2.metric("Known Red Team Events", f"{len(redteam_df):,}")
#     col3.metric("Our Detections", f"{len(detections):,}")

#     st.markdown("---")

#     col1, col2 = st.columns(2)
#     with col1:
#         st.subheader("Top 10 Computers by Failed Logins")
#         st.bar_chart(sus_counts.head(10))
#     with col2:
#         st.subheader(f"Confirmed Red Team Detections (Threshold > {failure_threshold})")
#         st.dataframe(detections)




# # pages/visualizations.py
# import streamlit as st
# import pandas as pd
# import glob
# import plotly.graph_objects as go

# @st.cache_data
# def load_data():
#     """Loads and prepares all necessary datasets with the new paths."""
#     # --- UPDATED FILE PATHS ---
#     auth_file_pattern = 'data/Auth/data_aa.csv'
#     redteam_file = 'data/RedTeam/redteam.csv'
    
#     auth_file_list = glob.glob(auth_file_pattern)
#     if not auth_file_list: return None, None
    
#     auth_df = pd.concat((pd.read_csv(f) for f in auth_file_list), ignore_index=True)
#     auth_df.columns = auth_df.columns.str.strip()
    
#     try:
#         redteam_df = pd.read_csv(redteam_file)
#         redteam_df.columns = redteam_df.columns.str.strip()
#     except FileNotFoundError:
#         return auth_df, None
        
#     return auth_df, redteam_df

# def show_page():
#     st.header("Phase 1: Descriptive Analytics & Visualizations")
    
#     auth_df, redteam_df = load_data()
    
#     if auth_df is None or redteam_df is None:
#         st.error("Data files not found. Please check the new paths in `data/Auth/` and `data/RedTeam/`.")
#         return

#     # --- Page Content ---
#     st.subheader("High-Level Overview")
#     col1, col2, col3 = st.columns(3)
#     col1.metric("Total Auth Events", f"{len(auth_df):,}")
#     col2.metric("Total Failed Logins", f"{auth_df[auth_df['status'] == 'Failure'].shape[0]:,}")
#     col3.metric("Known Red Team Events", f"{len(redteam_df):,}")
#     st.markdown("---")

#     # --- NEW VISUALIZATIONS ---
#     col1, col2 = st.columns(2)

#     with col1:
#         st.subheader("Top 10 Active Users (Successful Logins)")
#         # Filter for successful logons and count occurrences per user
#         successful_logins = auth_df[auth_df['status'] == 'Success']
#         top_users = successful_logins['dest_user_dom'].value_counts().head(10)
#         st.bar_chart(top_users)
        
#     with col2:
#         st.subheader("Top 10 Computers by Failed Logins")
#         failed_logins_df = auth_df[auth_df['status'] == 'Failure']
#         top_failed_comps = failed_logins_df['src_comp'].value_counts().head(10)
#         st.bar_chart(top_failed_comps)

#     st.markdown("---")
    
#     st.subheader("Top Authentication Flows (Source to Destination)")
    
#     # Calculate connection counts and get the top 20 for readability
#     flow_counts = auth_df.groupby(['src_comp', 'dest_comp']).size().reset_index(name='count')
#     top_flows = flow_counts.sort_values(by='count', ascending=False).head(20)

#     # Create the Sankey Diagram
#     all_nodes = pd.concat([top_flows['src_comp'], top_flows['dest_comp']]).unique()
#     node_map = {name: i for i, name in enumerate(all_nodes)}

#     fig = go.Figure(data=[go.Sankey(
#         node=dict(
#             pad=15,
#             thickness=20,
#             line=dict(color="black", width=0.5),
#             label=all_nodes,
#         ),
#         link=dict(
#             source=[node_map[src] for src in top_flows['src_comp']],
#             target=[node_map[dest] for dest in top_flows['dest_comp']],
#             value=top_flows['count']
#         )
#     )])

#     fig.update_layout(title_text="Top 20 Source-Destination Authentication Flows", font_size=10)
#     st.plotly_chart(fig, use_container_width=True)

# # Call the function to render the page
# show_page()





#pages/visualizations.py
import streamlit as st
import pandas as pd
import glob
import plotly.express as px

@st.cache_data
def load_data():
    """Loads, caches, and prepares all necessary datasets."""
    auth_file_pattern = 'data/Auth/data_aa.csv'
    redteam_file = 'data/RedTeam/redteam.csv'
    
    auth_file_list = glob.glob(auth_file_pattern)
    if not auth_file_list: return None, None
    
    auth_df = pd.concat((pd.read_csv(f) for f in auth_file_list), ignore_index=True)
    auth_df.columns = auth_df.columns.str.strip()
    
    # Convert time to datetime objects
    auth_df['timestamp'] = pd.to_datetime(auth_df['time'], unit='s')
    auth_df['day_of_week'] = auth_df['timestamp'].dt.day_name()
    auth_df['hour'] = auth_df['timestamp'].dt.hour
    
    try:
        redteam_df = pd.read_csv(redteam_file)
        redteam_df.columns = redteam_df.columns.str.strip()
    except FileNotFoundError:
        return auth_df, None
        
    return auth_df, redteam_df

def style_log_entry(row, compromise_time):
    """Applies color coding to the user journey log entries."""
    if row['status'] == 'Failure':
        return ['background-color: #ffcccc'] * len(row) # Light red for failures
    if row['time'] == compromise_time:
        return ['background-color: #ffeb99'] * len(row) # Yellow for the compromise event
    if row['status'] == 'Success' and row['time'] > compromise_time:
        return ['background-color: #ccffcc'] * len(row) # Light green for post-compromise success
    return [''] * len(row)

def show_page():
    st.header("📊 Advanced Analytics & Visualizations")
    
    auth_df, redteam_df = load_data()
    
    if auth_df is None or redteam_df is None:
        st.error("Data files not found.")
        return

    # --- 1. INTERACTIVE FILTERS ---
    st.sidebar.header("Interactive Filters")
    # Get top 100 computers for filter performance
    top_100_comps = auth_df['src_comp'].value_counts().head(100).index.tolist()
    selected_comp = st.sidebar.selectbox("Filter by Source Computer", ["All"] + top_100_comps)

    if selected_comp != "All":
        auth_df = auth_df[auth_df['src_comp'] == selected_comp]

    # --- PAGE CONTENT ---
    st.subheader("High-Level Overview")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Auth Events (in selection)", f"{len(auth_df):,}")
    col2.metric("Total Failed Logins (in selection)", f"{auth_df[auth_df['status'] == 'Failure'].shape[0]:,}")
    col3.metric("Known Red Team Events", f"{len(redteam_df):,}")
    st.markdown("---")

    # --- 2. ACTIVITY HEATMAP ---
    st.subheader("Authentication Activity Heatmap (Day of Week vs. Hour)")
    # Create a pivot table for the heatmap
    heatmap_data = auth_df.pivot_table(
        index='day_of_week', 
        columns='hour', 
        values='time', 
        aggfunc='count'
    ).fillna(0)
    # Order days correctly
    day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    heatmap_data = heatmap_data.reindex(day_order)
    
    fig = px.imshow(heatmap_data, labels=dict(x="Hour of Day", y="Day of Week", color="Event Count"),
                    title="Heatmap of Authentication Events")
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        # --- 3. ATTACKER STAGING GROUNDS ---
        st.subheader("Top Attacker Staging Grounds")
        st.info("Source computers most frequently used in Red Team attacks.")
        staging_grounds = redteam_df['src_computer'].value_counts().head(10)
        st.bar_chart(staging_grounds)

    with col2:
        # --- 4. COMPROMISED USER JOURNEY ---
        st.subheader("Compromised User Journey")
        st.info("Select a known compromised user to trace their activity.")
        compromised_users = redteam_df['user'].unique()
        selected_user = st.selectbox("Select a Compromised User", compromised_users)

        if selected_user:
            # Get all events for this user
            user_journey_df = auth_df[auth_df['dest_user_dom'] == selected_user].sort_values('time')
            
            # Find the exact compromise time
            compromise_event = redteam_df[redteam_df['user'] == selected_user].iloc[0]
            compromise_time = compromise_event['timestamp']
            
            st.write(f"Displaying journey for **{selected_user}**. Compromise at time: **{compromise_time}**.")
            
            # Apply conditional formatting
            styled_df = user_journey_df.style.apply(
                style_log_entry, compromise_time=compromise_time, axis=1
            )
            st.dataframe(styled_df, use_container_width=True)

# Call the function to render the page
show_page()














## pages/visualizations.py
# import streamlit as st
# import pandas as pd
# import plotly.express as px

# def style_log_entry(row, compromise_time):
#     """Applies color coding to the user journey log entries."""
#     if row['status'] == 'Failure':
#         return ['background-color: #ffcccc'] * len(row)
#     if row['time'] == compromise_time:
#         return ['background-color: #ffeb99'] * len(row)
#     if row['status'] == 'Success' and row['time'] > compromise_time:
#         return ['background-color: #ccffcc'] * len(row)
#     return [''] * len(row)

# def show_page():
#     st.header("Phase 1: Advanced Analytics & Visualizations")

#     if 'auth_df' not in st.session_state or 'redteam_df' not in st.session_state:
#         st.warning("Please load your data on the main page first.")
#         return

#     auth_df = st.session_state.auth_df
#     redteam_df = st.session_state.redteam_df
    
#     # --- Interactive Filters ---
#     st.sidebar.header("Interactive Filters")
#     top_100_comps = auth_df['src_comp'].value_counts().head(100).index.tolist()
#     selected_comp = st.sidebar.selectbox("Filter by Source Computer", ["All"] + top_100_comps)

#     if selected_comp != "All":
#         auth_df_filtered = auth_df[auth_df['src_comp'] == selected_comp].copy()
#     else:
#         auth_df_filtered = auth_df.copy()

#     # --- Page Content ---
#     st.subheader("High-Level Overview")
#     col1, col2, col3 = st.columns(3)
#     col1.metric("Total Auth Events (in selection)", f"{len(auth_df_filtered):,}")
#     col2.metric("Total Failed Logins (in selection)", f"{auth_df_filtered[auth_df_filtered['status'] == 'Failure'].shape[0]:,}")
#     col3.metric("Known Red Team Events", f"{len(redteam_df):,}")
#     st.markdown("---")

#     # --- Activity Heatmap ---
#     st.subheader("Authentication Activity Heatmap")
#     heatmap_data = auth_df_filtered.pivot_table(index='day_of_week', columns='hour', values='time', aggfunc='count').fillna(0)
#     day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
#     heatmap_data = heatmap_data.reindex(day_order)
#     fig = px.imshow(heatmap_data, labels=dict(x="Hour of Day", y="Day of Week", color="Event Count"))
#     st.plotly_chart(fig, use_container_width=True)
#     st.markdown("---")
    
#     col1, col2 = st.columns(2)
#     with col1:
#         st.subheader("Top Attacker Staging Grounds")
#         st.info("Source computers most frequently used in Red Team attacks.")
#         staging_grounds = redteam_df['src_comp'].value_counts().head(10)
#         st.bar_chart(staging_grounds)

#     with col2:
#         st.subheader("Compromised User Journey")
#         st.info("Select a known compromised user to trace their activity.")
#         compromised_users = redteam_df['user'].unique()
#         selected_user = st.selectbox("Select a Compromised User", compromised_users)

#         if selected_user:
#             user_journey_df = auth_df[auth_df['dest_user_dom'] == selected_user].sort_values('time')
            
#             # --- ADDED ROBUSTNESS CHECK ---
#             if user_journey_df.empty:
#                 st.warning(f"No authentication events found for user {selected_user} in the loaded data.")
#             else:
#                 compromise_event = redteam_df[redteam_df['user'] == selected_user].iloc[0]
#                 compromise_time = compromise_event['time']
                
#                 # --- CORRECTED TYPO HERE ---
#                 st.write(f"Displaying journey for **{selected_user}**. Compromise at time: **{compromise_time}**.")
                
#                 styled_df = user_journey_df.style.apply(style_log_entry, compromise_time=compromise_time, axis=1)
#                 st.dataframe(styled_df, use_container_width=True)

# # Call the function to render the page
# show_page()