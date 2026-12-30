# # analysis/ai.py
# import pandas as pd
# import streamlit as st
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.model_selection import train_test_split
# from sklearn.metrics import accuracy_score, confusion_matrix
# from sklearn.preprocessing import LabelEncoder
# import numpy as np

# def train_threat_model(auth_df, redteam_df):
#     """
#     Trains a model and returns it + the encoders needed for future predictions.
#     """
#     if auth_df is None or auth_df.empty:
#         st.error("Authentication Data is empty.")
#         return None, None, 0, None

#     df = auth_df.copy()

#     # 1. Normalize Column Names
#     column_map = {
#         'source_computer': 'src_comp', 'src': 'src_comp', 
#         'destination_computer': 'dest_comp', 'dest': 'dest_comp', 
#         'authentication_type': 'auth_type'
#     }
#     df = df.rename(columns=column_map)
    
#     # Fallback for columns
#     if 'src_comp' not in df.columns and len(df.columns) >= 6:
#         df.rename(columns={df.columns[3]: 'src_comp', df.columns[4]: 'dest_comp', df.columns[5]: 'auth_type'}, inplace=True)

#     df = df.dropna(subset=['src_comp', 'dest_comp', 'auth_type'])

#     # 2. Labeling (Ground Truth)
#     rt_src_col = 'src_comp' if 'src_comp' in redteam_df.columns else redteam_df.columns[2]
#     bad_sources = set(redteam_df[rt_src_col].unique())
#     df['is_malicious'] = df['src_comp'].apply(lambda x: 1 if x in bad_sources else 0)

#     # 3. Encoding (Critical for taking new inputs later)
#     # We use LabelEncoder so we can save the mapping
#     le_src = LabelEncoder()
#     le_dest = LabelEncoder()
#     le_auth = LabelEncoder()

#     # Fit on all available data (astype(str) handles mixed types)
#     df['src_code'] = le_src.fit_transform(df['src_comp'].astype(str))
#     df['dest_code'] = le_dest.fit_transform(df['dest_comp'].astype(str))
#     df['auth_type_code'] = le_auth.fit_transform(df['auth_type'].astype(str))

#     encoders = {
#         'src': le_src,
#         'dest': le_dest,
#         'auth': le_auth
#     }

#     # 4. Training
#     features = ['src_code', 'dest_code', 'auth_type_code']
#     X = df[features]
#     y = df['is_malicious']

#     # Handle case with no malicious events in sample
#     if y.sum() == 0:
#         st.warning("⚠️ Training data contains NO malicious events. Model will bias towards 'Benign'.")

#     X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
    
#     clf = RandomForestClassifier(n_estimators=50, random_state=42)
#     clf.fit(X_train, y_train)
    
#     # Calculate accuracy for display
#     y_pred = clf.predict(X_test)
#     acc = accuracy_score(y_test, y_pred)
    
#     return clf, encoders, acc, df # Return df to populate dropdowns

# def predict_live_event(model, encoders, src_input, dest_input, auth_input):
#     """
#     Takes raw text input, encodes it, and returns the prediction.
#     """
#     try:
#         # Handle "New" computers not seen in training
#         # If user types "C9999" and we never saw it, we assign a default (0) or handle error
        
#         def safe_transform(encoder, value):
#             if value in encoder.classes_:
#                 return encoder.transform([value])[0]
#             else:
#                 return -1 # Unknown value code

#         s_code = safe_transform(encoders['src'], src_input)
#         d_code = safe_transform(encoders['dest'], dest_input)
#         a_code = safe_transform(encoders['auth'], auth_input)

#         if s_code == -1 or d_code == -1:
#             return "Unknown Entity (Not in Training Data)"

#         # Predict
#         prediction = model.predict([[s_code, d_code, a_code]])
#         probability = model.predict_proba([[s_code, d_code, a_code]])[0][1] # Probability of being malicious
        
#         return "Malicious" if prediction[0] == 1 else "Benign", probability

#     except Exception as e:
#         return f"Error: {e}", 0.0