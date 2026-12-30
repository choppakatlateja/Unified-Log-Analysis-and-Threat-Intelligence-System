# # app.py
# import streamlit as st
# import pandas as pd
# import glob

# # Import the page-handling functions from the pages directory
# from pages import visualizations, clustering, ml_detection

# # --- Page Configuration ---
# st.set_page_config(
#     page_title="Cyber-Security Log Analysis",
#     layout="wide",
# )

# # --- Data Loading ---
# @st.cache_data
# def load_data():
#     """Loads, caches, and prepares all necessary datasets."""
#     # Load Auth Data
#     auth_files = glob.glob('data/Auth/data_aa.csv')
#     if not auth_files:
#         return None, None
#     auth_df = pd.concat((pd.read_csv(f) for f in auth_files), ignore_index=True)
#     auth_df.columns = auth_df.columns.str.strip() # Clean column names

#     # Load Red Team Data
#     try:
#         redteam_df = pd.read_csv('data/RedTeam/redteam.csv')
#         redteam_df.columns = redteam_df.columns.str.strip()
#     except FileNotFoundError:
#         return auth_df, None

#     return auth_df, redteam_df

# auth_df, redteam_df = load_data()

# # --- Main App ---
# st.title("Cyber-Security Log Analysis Dashboard 🛡️")

# # --- Sidebar Navigation ---
# st.sidebar.title("Navigation")
# page_selection = st.sidebar.radio(
#     "Go to",
#     ["Descriptive Visualizations", "Log Clustering", "ML Anomaly Detection"]
# )

# # --- Page Routing ---
# if auth_df is None or redteam_df is None:
#     st.error("Data files not found. Please ensure `data/Auth/data_aa.csv` and `data/RedTeam/redteam.csv` exist.")
# else:
#     if page_selection == "Descriptive Visualizations":
#         visualizations.show_page(auth_df, redteam_df)
#     elif page_selection == "Log Clustering":
#         clustering.show_page(auth_df, redteam_df)
#     elif page_selection == "ML Anomaly Detection":
#         ml_detection.show_page(auth_df, redteam_df)





# app.py
# import streamlit as st

# st.set_page_config(
#     page_title="Cyber-Security Log Analysis",
#     layout="wide",
# )

# st.title("Cyber-Security Log Analysis Dashboard 🛡️")
# st.header("Welcome!")
# st.info("Please select a page from the sidebar to begin your analysis.")

# # That's it! No more data loading or routing in this file.




# app.py
# import streamlit as st
# import pandas as pd
# import os
# import glob

# # --- Page Configuration ---
# st.set_page_config(
#     page_title="Folder-Based Log Analyzer",
#     layout="wide",
# )

# st.title("Cyber-Security Log Analyzer 🛡️")

# # --- Sidebar for Folder Path Input ---
# with st.sidebar:
#     st.header("Data Source")
#     # Use a text input to get the folder path from the user
#     folder_path = st.text_input("D:\Teja\Semester 7\Major Project Phase I\Log Analysis Project\data")

#     if st.button("Load Data"):
#         if folder_path and os.path.isdir(folder_path):
#             with st.spinner("Searching for files and loading data..."):
#                 # --- Construct paths to the sub-folders and files ---
#                 auth_path_pattern = os.path.join(folder_path, 'Auth', '*.csv')
#                 redteam_path = os.path.join(folder_path, 'RedTeam', 'redteam.csv')

#                 # Find all authentication files
#                 auth_files = glob.glob(auth_path_pattern)

#                 # Check if files exist
#                 if not auth_files or not os.path.exists(redteam_path):
#                     st.error("Error: Could not find 'Auth' and/or 'RedTeam' sub-folders with the required CSV files. Please check the path and folder structure.")
#                 else:
#                     # Load and process Auth data
#                     auth_df_list = [pd.read_csv(file) for file in auth_files]
#                     auth_df = pd.concat(auth_df_list, ignore_index=True)
#                     auth_df.columns = auth_df.columns.str.strip()
#                     auth_df['timestamp'] = pd.to_datetime(auth_df['time'], unit='s')
#                     auth_df['day_of_week'] = auth_df['timestamp'].dt.day_name()
#                     auth_df['hour'] = auth_df['timestamp'].dt.hour
                    
#                     # Load Red Team data
#                     redteam_df = pd.read_csv(redteam_path)
#                     redteam_df.columns = redteam_df.columns.str.strip()

#                     # Store DataFrames in session state
#                     st.session_state.auth_df = auth_df
#                     st.session_state.redteam_df = redteam_df
                    
#                     st.success("Data loaded successfully!")
#         else:
#             st.error("Please enter a valid folder path.")

# # --- Main Page Content ---
# st.info("Enter the path to your data folder in the sidebar and click 'Load Data'. Then, select a page to begin the analysis.")

# if 'auth_df' in st.session_state:
#     st.subheader("Authentication Data Preview")
#     st.dataframe(st.session_state.auth_df.head())















# app.py
# import streamlit as st
# import pandas as pd
# import os
# import glob
# import streamlit.components.v1 as components
# import plotly.express as px

# # --- Import Custom Modules ---
# try:
#     import analysis.traffic as traffic_module
#     import analysis.graphs as graphs_module
#     import analysis.ai as ai_module
#     import analysis.dns as dns_module
#     import analysis.process as proc_module
#     import analysis.reporting as report_module
# except ImportError as e:
#     st.warning(f"⚠️ Import Error: {e}. Check your 'analysis' folder.")

# st.set_page_config(page_title="LANL Security Suite (Final)", layout="wide")
# st.title("🛡️ LANL Major Project: Final Security Suite")

# # --- Sidebar ---
# with st.sidebar:
#     st.header("1. Data Loading")
#     folder_path = st.text_input("Dataset Path", value=r"D:\Teja\Semester 8\Major Project Phase II\Log Analysis Project\data")
    
#     if st.button("Load All Data"):
#         if os.path.isdir(folder_path):
#             with st.spinner("Loading Multi-Source Data from all files..."):
                
#                 # --- Helper Function to Load Multiple Files ---
#                 def load_folder_data(subfolder, file_pattern, col_names, limit_per_file=100000):
#                     # 1. Look in the subfolder (e.g., data/Flows/*.txt)
#                     search_path = os.path.join(folder_path, subfolder, file_pattern)
#                     files = glob.glob(search_path)
                    
#                     # 2. Fallback: If subfolder missing, look in root (e.g., data/flows.txt)
#                     if not files:
#                         root_search = os.path.join(folder_path, file_pattern.replace("*", "")) 
#                         if os.path.exists(root_search):
#                             files = [root_search]

#                     if not files:
#                         return None
                    
#                     # 3. Iterate and Merge
#                     df_list = []
#                     for f in files:
#                         try:
#                             # Read each file
#                             temp_df = pd.read_csv(f, names=col_names, nrows=limit_per_file)
#                             df_list.append(temp_df)
#                         except Exception as e:
#                             st.warning(f"Skipped bad file {os.path.basename(f)}: {e}")
                            
#                     if df_list:
#                         return pd.concat(df_list, ignore_index=True)
#                     return None

#                 # --- 1. Load Auth (Existing Logic Preserved) ---
#                 auth_files = glob.glob(os.path.join(folder_path, 'Auth', '*.csv'))
#                 if auth_files:
#                     # Load up to 200k rows per auth file
#                     auth_dfs = [pd.read_csv(f, nrows=200000) for f in auth_files]
#                     auth_df = pd.concat(auth_dfs, ignore_index=True)
                    
#                     # Clean headers
#                     if len(auth_df.columns) == 9: 
#                         auth_df.columns = ['time', 'src_user_dom', 'dest_user_dom', 'src_comp', 'dest_comp', 'auth_type', 'login_type', 'auth_orient', 'status']
#                     else:
#                         auth_df.columns = auth_df.columns.str.strip()
#                     st.session_state.auth_df = auth_df

#                 # --- 2. Load Red Team ---
#                 redteam_path = os.path.join(folder_path, 'RedTeam', 'redteam.csv')
#                 if os.path.exists(redteam_path):
#                     st.session_state.redteam_df = pd.read_csv(redteam_path, names=['time', 'user', 'src_comp', 'dest_comp'])

#                 # --- 3. Load Flows (Multiple Files Supported) ---
#                 flows = load_folder_data('Flows', '*.txt', 
#                                          ['time','dur','src','src_port','dest','dest_port','proto','pkts','byte_count'])
#                 if flows is not None: st.session_state.flows_df = flows
                
#                 # --- 4. Load DNS (Multiple Files Supported) ---
#                 dns = load_folder_data('DNS', '*.txt', 
#                                        ['time','src','dest'])
#                 if dns is not None: st.session_state.dns_df = dns

#                 # --- 5. Load Proc (Multiple Files Supported) ---
#                 proc = load_folder_data('Proc', '*.txt', 
#                                         ['time','user','computer','process_name','event_type'])
#                 if proc is not None: st.session_state.proc_df = proc

#             st.success("✅ Multi-Source Data Loaded Successfully!")
#         else:
#             st.error("Invalid Path")

#     st.markdown("---")
#     st.header("2. Navigation")
#     modules = ["Overview", "Network Traffic", "Threat Graph", "AI Prediction", "DNS Forensics", "Process Analysis", "Generate Report"]
#     page = st.radio("Select Module:", modules)

# # --- Main Logic ---

# if page == "Overview":
#     st.info("System Overview. Load data to view statistics.")
#     if 'auth_df' in st.session_state:
#         c1, c2, c3 = st.columns(3)
#         c1.metric("Auth Events", len(st.session_state.auth_df))
        
#         # Safe access to optional dataframes
#         c2.metric("Flow Events", len(st.session_state.flows_df) if 'flows_df' in st.session_state else "Not Loaded")
#         c3.metric("DNS Lookups", len(st.session_state.dns_df) if 'dns_df' in st.session_state else "Not Loaded")

# elif page == "Network Traffic":
#     st.header("🌊 Network Traffic")
#     if 'flows_df' in st.session_state:
#         talkers, scanners = traffic_module.analyze_traffic_anomalies(st.session_state.flows_df)
#         c1, c2 = st.columns(2)
#         with c1:
#             st.subheader("High Bandwidth Users")
#             if talkers is not None:
#                 st.bar_chart(talkers.set_index('src')['byte_count'])
#         with c2:
#             st.subheader("Port Scanners")
#             if scanners is not None:
#                 st.bar_chart(scanners.set_index('src')['unique_ports_scanned'])
#     else:
#         st.error("Flows data missing.")

# elif page == "Threat Graph":
#     st.header("🕸️ Lateral Movement Graph")
#     if 'auth_df' in st.session_state and 'redteam_df' in st.session_state:
#         if st.button("Generate Graph"):
#             path = graphs_module.generate_interactive_graph(st.session_state.auth_df, st.session_state.redteam_df)
#             with open(path, 'r', encoding='utf-8') as f:
#                 components.html(f.read(), height=600, scrolling=True)
#     else:
#         st.warning("Please load Auth and RedTeam data first.")

# # In app.py

# elif page == "AI Prediction":
#     st.header("🤖 AI Threat Predictor (Live)")

#     if 'auth_df' in st.session_state and 'redteam_df' in st.session_state:
        
#         # 1. Train the Model (Only once ideally, or on button click)
#         if 'ai_model' not in st.session_state:
#             st.info("⚠️ Model not trained yet. Click below to initialize.")
            
#         if st.button("Train/Retrain Model"):
#             with st.spinner("Training Random Forest Model..."):
#                 model, encoders, acc, train_df = ai_module.train_threat_model(
#                     st.session_state.auth_df, st.session_state.redteam_df
#                 )
#                 # Save to session state so we can use it for prediction
#                 st.session_state.ai_model = model
#                 st.session_state.ai_encoders = encoders
#                 st.session_state.ai_acc = acc
#                 st.session_state.unique_src = train_df['src_comp'].unique()
#                 st.session_state.unique_dest = train_df['dest_comp'].unique()
#                 st.session_state.unique_auth = train_df['auth_type'].unique()
                
#             st.success(f"Model Trained! Accuracy: {acc*100:.2f}%")

#         st.markdown("---")

#         # 2. Live Prediction Interface
#         if 'ai_model' in st.session_state:
#             st.subheader("🔮 Test a Specific Event")
            
#             c1, c2, c3 = st.columns(3)
            
#             # Dropdowns populated with real data from training
#             with c1:
#                 src_input = st.selectbox("Source Computer", st.session_state.unique_src)
#             with c2:
#                 dest_input = st.selectbox("Destination Computer", st.session_state.unique_dest)
#             with c3:
#                 auth_input = st.selectbox("Auth Type", st.session_state.unique_auth)
                
#             if st.button("Predict Threat Level"):
#                 result, prob = ai_module.predict_live_event(
#                     st.session_state.ai_model, 
#                     st.session_state.ai_encoders, 
#                     src_input, dest_input, auth_input
#                 )
                
#                 if result == "Malicious":
#                     st.error(f"🚨 ALERT: POTENTIAL THREAT DETECTED")
#                     st.metric("Threat Probability", f"{prob*100:.2f}%")
#                 else:
#                     st.success(f"✅ Safe Event")
#                     st.metric("Safety Confidence", f"{(1-prob)*100:.2f}%")
                    
#     else:
#         st.warning("Please load Auth and RedTeam data first.")

# elif page == "DNS Forensics":
#     st.header("🌐 DNS Command & Control Detection")
#     if 'dns_df' in st.session_state:
#         top, infected = dns_module.analyze_dns_anomalies(st.session_state.dns_df)
#         c1, c2 = st.columns(2)
#         with c1:
#             st.subheader("Most Common Domains")
#             st.write(top)
#         with c2:
#             st.subheader("Suspected Infected Hosts")
#             st.caption("Computers visiting 'Rare' domains (Single-visitor domains)")
#             if infected is not None:
#                 st.bar_chart(infected.set_index('src_computer')['unique_rare_domains_visited'])
#     else:
#         st.error("DNS data missing (dns.txt).")

# elif page == "Process Analysis":
#     st.header("⚙️ Endpoint Process Analysis")
#     if 'proc_df' in st.session_state:
#         counts, suspicious = proc_module.analyze_process_anomalies(st.session_state.proc_df)
#         c1, c2 = st.columns(2)
#         with c1:
#             st.subheader("High Process Volume Users")
#             if counts is not None:
#                 st.bar_chart(counts.set_index('user')['processes_started'])
#         with c2:
#             st.subheader("Computers running Rare Processes")
#             st.caption("Potential custom malware execution")
#             if suspicious is not None:
#                 st.bar_chart(suspicious.set_index('computer')['rare_processes_run'])
#     else:
#         st.error("Process data missing (proc.txt).")

# elif page == "Generate Report":
#     st.header("📄 Automated Forensic Report")
#     if st.button("Download PDF Summary"):
#         if 'auth_df' in st.session_state:
#             # Get stats
#             auth_count = len(st.session_state.auth_df)
#             red_count = len(st.session_state.redteam_df) if 'redteam_df' in st.session_state else 0
#             acc = st.session_state.get('ai_acc', 0.0)
            
#             pdf_file = report_module.generate_pdf_report(auth_count, red_count, acc)
            
#             with open(pdf_file, "rb") as f:
#                 st.download_button("Click to Save PDF", f, file_name="Major_Project_Report.pdf")
#         else:
#             st.error("Load data first.")









# app.py
import streamlit as st
import pandas as pd
import os
import glob
import streamlit.components.v1 as components
import plotly.express as px

# --- Import Custom Modules ---
try:
    import analysis.traffic as traffic_module
    import analysis.graphs as graphs_module
    import analysis.ai as ai_module
    import analysis.dns as dns_module
    import analysis.process as proc_module
    import analysis.reporting as report_module
except ImportError as e:
    st.warning(f"⚠️ Import Error: {e}. Check your 'analysis' folder.")

st.set_page_config(page_title="LANL Security Suite", layout="wide")
st.title("🛡️ Unified Log Analysis and Threat Intelligence System")

# --- Helper Function for Visualizations ---
# --- Helper Function for Visualizations ---
def style_log_entry(row, compromise_time):
    """Applies color coding to the user journey log entries. Safely handles type mismatches."""
    
    # 1. Safely convert both times to numbers (floats) for mathematical comparison
    try:
        r_time = float(row['time']) if 'time' in row else 0.0
        c_time = float(compromise_time)
    except (ValueError, TypeError):
        # Fallback if the data is unparseable
        r_time = 0.0
        c_time = 0.0

    # 2. Apply Styles
    if 'status' in row and row['status'] == 'Failure':
        return ['background-color: #ffcccc'] * len(row) # Light red for failures
        
    if 'time' in row and r_time == c_time:
        return ['background-color: #ffeb99'] * len(row) # Yellow for compromise event
        
    if 'status' in row and row['status'] == 'Success' and r_time > c_time:
        return ['background-color: #ccffcc'] * len(row) # Light green for post-compromise success
        
    return [''] * len(row)

# --- Sidebar ---
with st.sidebar:
    st.header("1. Data Loading")
    folder_path = st.text_input("Dataset Path", value=r"D:\Teja\Semester 8\Major Project Phase II\Log Analysis Project\data")
    
    if st.button("Load All Data"):
        if os.path.isdir(folder_path):
            with st.spinner("Loading Multi-Source Data from all files..."):
                
                # --- Helper Function to Load Multiple Files ---
                def load_folder_data(subfolder, file_pattern, col_names, limit_per_file=100000):
                    search_path = os.path.join(folder_path, subfolder, file_pattern)
                    files = glob.glob(search_path)
                    
                    if not files:
                        root_search = os.path.join(folder_path, file_pattern.replace("*", "")) 
                        if os.path.exists(root_search):
                            files = [root_search]

                    if not files:
                        return None
                    
                    df_list = []
                    for f in files:
                        try:
                            temp_df = pd.read_csv(f, names=col_names, nrows=limit_per_file)
                            df_list.append(temp_df)
                        except Exception as e:
                            st.warning(f"Skipped bad file {os.path.basename(f)}: {e}")
                            
                    if df_list:
                        return pd.concat(df_list, ignore_index=True)
                    return None

                # --- 1. Load Auth ---
                auth_files = glob.glob(os.path.join(folder_path, 'Auth', '*.csv'))
                if auth_files:
                    auth_dfs = [pd.read_csv(f, nrows=200000) for f in auth_files]
                    auth_df = pd.concat(auth_dfs, ignore_index=True)
                    
                    if len(auth_df.columns) == 9: 
                        auth_df.columns = ['time', 'src_user_dom', 'dest_user_dom', 'src_comp', 'dest_comp', 'auth_type', 'login_type', 'auth_orient', 'status']
                    else:
                        auth_df.columns = auth_df.columns.str.strip()
                    
                    # Pre-calculate time for visualizations
                    if 'time' in auth_df.columns:
                        auth_df['timestamp'] = pd.to_datetime(auth_df['time'], unit='s', errors='coerce')
                        auth_df['day_of_week'] = auth_df['timestamp'].dt.day_name()
                        auth_df['hour'] = auth_df['timestamp'].dt.hour
                        
                    st.session_state.auth_df = auth_df

                # --- 2. Load Red Team ---
                redteam_path = os.path.join(folder_path, 'RedTeam', 'redteam.csv')
                if os.path.exists(redteam_path):
                    st.session_state.redteam_df = pd.read_csv(redteam_path, names=['time', 'user', 'src_comp', 'dest_comp'])

                # --- 3. Load Flows ---
                flows = load_folder_data('Flows', '*.txt', ['time','dur','src','src_port','dest','dest_port','proto','pkts','byte_count'])
                if flows is not None: st.session_state.flows_df = flows
                
                # --- 4. Load DNS ---
                dns = load_folder_data('DNS', '*.txt', ['time','src','dest'])
                if dns is not None: st.session_state.dns_df = dns

                # --- 5. Load Proc ---
                proc = load_folder_data('Proc', '*.txt', ['time','user','computer','process_name','event_type'])
                if proc is not None: st.session_state.proc_df = proc

            st.success("✅ Multi-Source Data Loaded Successfully!")
        else:
            st.error("Invalid Path")

    st.markdown("---")
    st.header("2. Navigation")
    modules = ["Overview", "Advanced Visualizations", "Network Traffic", "Threat Graph", "DNS Forensics", "Process Analysis"]
    # modules = ["Overview", "Advanced Visualizations", "Network Traffic", "Threat Graph", "AI Prediction", "DNS Forensics", "Process Analysis", "Generate Report"]
    page = st.radio("Select Module:", modules)

# --- Main Logic ---

if page == "Overview":
    st.info("System Overview. Load data to view statistics.")
    if 'auth_df' in st.session_state:
        c1, c2, c3 = st.columns(3)
        c1.metric("Auth Events", len(st.session_state.auth_df))
        c2.metric("Flow Events", len(st.session_state.flows_df) if 'flows_df' in st.session_state else "Not Loaded")
        c3.metric("DNS Lookups", len(st.session_state.dns_df) if 'dns_df' in st.session_state else "Not Loaded")

elif page == "Advanced Visualizations":
    st.header("📊 Advanced Analytics & Visualizations")
    if 'auth_df' in st.session_state and 'redteam_df' in st.session_state:
        auth_df = st.session_state.auth_df
        redteam_df = st.session_state.redteam_df
        
        # --- Activity Heatmap ---
        if 'day_of_week' in auth_df.columns and 'hour' in auth_df.columns:
            st.subheader("Authentication Activity Heatmap")
            heatmap_data = auth_df.pivot_table(index='day_of_week', columns='hour', values='time', aggfunc='count').fillna(0)
            day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
            existing_days = [day for day in day_order if day in heatmap_data.index]
            heatmap_data = heatmap_data.reindex(existing_days)
            
            fig = px.imshow(heatmap_data, labels=dict(x="Hour of Day", y="Day of Week", color="Event Count"), title="Weekly Login Patterns")
            st.plotly_chart(fig, use_container_width=True)
            st.markdown("---")

        c1, c2 = st.columns(2)
        with c1:
            # --- Staging Grounds ---
            st.subheader("Top Attacker Staging Grounds")
            rt_src_col = 'src_comp' if 'src_comp' in redteam_df.columns else redteam_df.columns[2]
            staging_grounds = redteam_df[rt_src_col].value_counts().head(10)
            st.bar_chart(staging_grounds)

        with c2:
            # --- User Journey ---
            st.subheader("Compromised User Journey")
            if 'user' in redteam_df.columns:
                selected_user = st.selectbox("Select a Compromised User", redteam_df['user'].unique())
                if selected_user:
                    auth_user_col = 'dest_user_dom' if 'dest_user_dom' in auth_df.columns else auth_df.columns[1]
                    user_journey = auth_df[auth_df[auth_user_col] == selected_user].sort_values('time')
                    
                    if not user_journey.empty:
                        comp_event = redteam_df[redteam_df['user'] == selected_user].iloc[0]
                        comp_time = comp_event['time']
                        st.caption(f"Compromise exact time: {comp_time}")
                        styled_df = user_journey.style.apply(style_log_entry, compromise_time=comp_time, axis=1)
                        st.dataframe(styled_df, use_container_width=True)
                    else:
                        st.warning("No auth data found for this user.")
    else:
        st.warning("Please load Auth and RedTeam data first.")

elif page == "Network Traffic":
    st.header("🌊 Network Traffic")
    if 'flows_df' in st.session_state:
        talkers, scanners = traffic_module.analyze_traffic_anomalies(st.session_state.flows_df)
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("High Bandwidth Users")
            if talkers is not None: st.bar_chart(talkers.set_index('src')['byte_count'])
        with c2:
            st.subheader("Port Scanners")
            if scanners is not None: st.bar_chart(scanners.set_index('src')['unique_ports_scanned'])
    else:
        st.error("Flows data missing.")

elif page == "Threat Graph":
    st.header("🕸️ Lateral Movement Graph")
    if 'auth_df' in st.session_state and 'redteam_df' in st.session_state:
        if st.button("Generate Graph"):
            path = graphs_module.generate_interactive_graph(st.session_state.auth_df, st.session_state.redteam_df)
            with open(path, 'r', encoding='utf-8') as f:
                components.html(f.read(), height=600, scrolling=True)
    else:
        st.warning("Please load Auth and RedTeam data first.")

elif page == "AI Prediction":
    st.header("🤖 AI Threat Predictor (Live)")
    if 'auth_df' in st.session_state and 'redteam_df' in st.session_state:
        if 'ai_model' not in st.session_state:
            st.info("⚠️ Model not trained yet. Click below to initialize.")
            
        if st.button("Train/Retrain Model"):
            with st.spinner("Training Random Forest Model..."):
                model, encoders, acc, train_df = ai_module.train_threat_model(st.session_state.auth_df, st.session_state.redteam_df)
                st.session_state.ai_model = model
                st.session_state.ai_encoders = encoders
                st.session_state.ai_acc = acc
                st.session_state.unique_src = train_df['src_comp'].unique()
                st.session_state.unique_dest = train_df['dest_comp'].unique()
                st.session_state.unique_auth = train_df['auth_type'].unique()
            st.success(f"Model Trained! Accuracy: {acc*100:.2f}%")

        st.markdown("---")
        if 'ai_model' in st.session_state:
            st.subheader("🔮 Test a Specific Event")
            c1, c2, c3 = st.columns(3)
            with c1: src_input = st.selectbox("Source Computer", st.session_state.unique_src)
            with c2: dest_input = st.selectbox("Destination Computer", st.session_state.unique_dest)
            with c3: auth_input = st.selectbox("Auth Type", st.session_state.unique_auth)
                
            if st.button("Predict Threat Level"):
                result, prob = ai_module.predict_live_event(st.session_state.ai_model, st.session_state.ai_encoders, src_input, dest_input, auth_input)
                if result == "Malicious":
                    st.error(f"🚨 ALERT: POTENTIAL THREAT DETECTED")
                    st.metric("Threat Probability", f"{prob*100:.2f}%")
                else:
                    st.success(f"✅ Safe Event")
                    st.metric("Safety Confidence", f"{(1-prob)*100:.2f}%")
    else:
        st.warning("Please load Auth and RedTeam data first.")

elif page == "DNS Forensics":
    st.header("🌐 DNS Command & Control Detection")
    if 'dns_df' in st.session_state:
        top, infected = dns_module.analyze_dns_anomalies(st.session_state.dns_df)
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("Most Common Domains")
            st.write(top)
        with c2:
            st.subheader("Suspected Infected Hosts")
            st.caption("Computers visiting 'Rare' domains (Single-visitor domains)")
            if infected is not None: st.bar_chart(infected.set_index('src_computer')['unique_rare_domains_visited'])
    else:
        st.error("DNS data missing (dns.txt).")

elif page == "Process Analysis":
    st.header("⚙️ Endpoint Process Analysis")
    if 'proc_df' in st.session_state:
        counts, suspicious = proc_module.analyze_process_anomalies(st.session_state.proc_df)
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("High Process Volume Users")
            if counts is not None: st.bar_chart(counts.set_index('user')['processes_started'])
        with c2:
            st.subheader("Computers running Rare Processes")
            st.caption("Potential custom malware execution")
            if suspicious is not None: st.bar_chart(suspicious.set_index('computer')['rare_processes_run'])
    else:
        st.error("Process data missing (proc.txt).")

elif page == "Generate Report":
    st.header("📄 Automated Forensic Report")
    if st.button("Download PDF Summary"):
        if 'auth_df' in st.session_state and 'redteam_df' in st.session_state:
            acc = st.session_state.get('ai_acc', 0.0)
            
            # Now passing the full dataframes instead of just the counts!
            pdf_file = report_module.generate_pdf_report(st.session_state.auth_df, st.session_state.redteam_df, acc)
            
            with open(pdf_file, "rb") as f:
                st.download_button("Click to Save PDF", f, file_name="Major_Project_Report.pdf")
        else:
            st.error("Load Auth and Red Team data first.")



# pip install -r requirements.txt
# python -m streamlit run app.py