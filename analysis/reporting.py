# # analysis/reporting.py
# from fpdf import FPDF
# import pandas as pd

# class PDFReport(FPDF):
#     def header(self):
#         self.set_font('Arial', 'B', 12)
#         self.cell(0, 10, 'LANL Cyber Security Forensic Report', 0, 1, 'C')
#         self.ln(10)

#     def footer(self):
#         self.set_y(-15)
#         self.set_font('Arial', 'I', 8)
#         self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

# def generate_pdf_report(auth_stats, redteam_stats, ai_accuracy):
#     pdf = PDFReport()
#     pdf.add_page()
#     pdf.set_font("Arial", size=12)
    
#     # Title Section
#     pdf.set_font("Arial", 'B', 16)
#     pdf.cell(0, 10, "Final Investigation Summary", 0, 1)
#     pdf.ln(5)
    
#     # Statistics
#     pdf.set_font("Arial", size=12)
#     pdf.cell(0, 10, f"Total Authentication Events Analyzed: {auth_stats:,}", 0, 1)
#     pdf.cell(0, 10, f"Confirmed Red Team Compromise Events: {redteam_stats:,}", 0, 1)
#     pdf.ln(5)
    
#     # AI Performance
#     pdf.set_font("Arial", 'B', 14)
#     pdf.cell(0, 10, "AI Threat Detection Model", 0, 1)
#     pdf.set_font("Arial", size=12)
#     pdf.cell(0, 10, f"Model Accuracy: {ai_accuracy*100:.2f}%", 0, 1)
#     pdf.ln(5)
    
#     # Conclusion
#     pdf.set_font("Arial", 'B', 14)
#     pdf.cell(0, 10, "Conclusion", 0, 1)
#     pdf.set_font("Arial", size=12)
#     pdf.multi_cell(0, 10, "The system successfully correlated multi-source logs to identify anomalies. Network traffic analysis highlighted potential exfiltration, while the graph analysis pinpointed lateral movement paths consistent with Red Team activity.")
    
#     output_filename = "Forensic_Report.pdf"
#     pdf.output(output_filename)
#     return output_filename









# # analysis/reporting.py
# from fpdf import FPDF
# import pandas as pd
# import plotly.express as px
# import os

# def generate_pdf_report(auth_df, redteam_df, ai_accuracy):
#     """
#     Generates a PDF forensic report including Phase 1 visualizations 
#     and Phase 2 AI metrics.
#     """
#     # 1. Calculate Stats from DataFrames
#     auth_count = len(auth_df) if auth_df is not None else 0
#     red_count = len(redteam_df) if redteam_df is not None else 0
    
#     pdf = FPDF()
#     pdf.add_page()
    
#     # Header
#     pdf.set_font("Arial", 'B', 16)
#     pdf.cell(0, 10, "Unified Log Analysis & Threat Intelligence Report", 0, 1, 'C')
#     pdf.ln(10)
    
#     # Executive Summary Section
#     pdf.set_font("Arial", 'B', 12)
#     pdf.cell(0, 10, "1. Executive Summary", 0, 1)
#     pdf.set_font("Arial", '', 11)
#     pdf.cell(0, 10, f"Total Authentication Events Analyzed: {auth_count:,}", 0, 1)
#     pdf.cell(0, 10, f"Identified Red Team Compromise Events: {red_count:,}", 0, 1)
#     pdf.cell(0, 10, f"AI Model Prediction Accuracy: {ai_accuracy * 100:.2f}%", 0, 1)
#     pdf.ln(5)

#     # Visual Forensics Section (Phase 1)
#     pdf.set_font("Arial", 'B', 12)
#     pdf.cell(0, 10, "2. Visual Forensics: Authentication Heatmap", 0, 1)
    
#     # Generate Heatmap Image using Kaleido
#     temp_img = "heatmap_export.png"
#     try:
#         if 'day_of_week' in auth_df.columns and 'hour' in auth_df.columns:
#             heatmap_data = auth_df.pivot_table(
#                 index='day_of_week', columns='hour', values='time', aggfunc='count'
#             ).fillna(0)
            
#             day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
#             existing_days = [day for day in day_order if day in heatmap_data.index]
#             heatmap_data = heatmap_data.reindex(existing_days)
            
#             fig = px.imshow(heatmap_data, title="User Activity Patterns")
#             fig.write_image(temp_img)
            
#             # Add image to PDF (Adjust width to fit page)
#             pdf.image(temp_img, x=10, y=None, w=180)
#             pdf.ln(5)
#     except Exception as e:
#         pdf.set_text_color(255, 0, 0)
#         pdf.cell(0, 10, f"Error generating heatmap: {str(e)}", 0, 1)
#         pdf.set_text_color(0, 0, 0)

#     # Analysis Section
#     pdf.ln(10)
#     pdf.set_font("Arial", 'B', 12)
#     pdf.cell(0, 10, "3. System Conclusion", 0, 1)
#     pdf.set_font("Arial", '', 11)
#     conclusion = (
#         "The system has successfully correlated multi-source logs to identify "
#         "lateral movement and anomalous login patterns. The AI engine provides "
#         "proactive threat scores to assist security analysts in rapid response."
#     )
#     pdf.multi_cell(0, 10, conclusion)

#     # Save and Cleanup
#     output_path = "Major_Project_Report.pdf"
#     pdf.output(output_path)
    
#     if os.path.exists(temp_img):
#         os.remove(temp_img)
        
#     return output_path