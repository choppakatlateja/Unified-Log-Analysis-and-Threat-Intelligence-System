# Unified Log Analysis and Threat Intelligence System (LANL Security Suite)

A multi-source log correlation and forensic visualization suite built with **Python**, **Streamlit**, **Pandas**, **Plotly**, **NetworkX/PyVis**, and **FPDF/Kaleido** for analyzing enterprise security logs from the LANL dataset across Phase 1 and Phase 2.

> **Scope Note:** Machine learning / AI-based threat prediction is intentionally excluded from the active implementation summary and reserved for **Future Scope**.

## Key Features

- **Multi-Source Log Ingestion:** Loads and normalizes up to 5 LANL log streams from `data/`:
  - Authentication (`Auth/*.csv`, up to 200,000 rows per file)
  - Network Flows (`Flows/*.txt`, up to 100,000 rows per file)
  - DNS Lookups (`DNS/*.txt`, up to 100,000 rows per file)
  - Process Events (`Proc/*.txt`, up to 100,000 rows per file)
  - Red Team Ground Truth (`RedTeam/redteam.csv`)
- **Advanced Visualizations:**
  - 24-hour by 7-day authentication activity heatmap
  - Top 10 attacker staging grounds chart
  - Compromised user journey table with status and compromise-time color coding
- **Network Traffic Analysis:** Identifies high-bandwidth talkers and potential port scanners.
- **Lateral Movement Graph:** Interactive NetworkX/PyVis graph mapping source/destination nodes, authentication edges, and Red Team paths.
- **DNS & Endpoint Forensics:** Highlights frequent domains, single-visitor rare domains, high-volume users, and rare process executions.
- **Automated Forensic PDF Reporting:** Generates `Major_Project_Report.pdf` using `FPDF` and exports Plotly heatmaps via `Kaleido`.

## Project Structure

```text
Log Analysis Project/
├── app.py
├── requirements.txt
├── analysis/
│   ├── __init__.py
│   ├── traffic.py
│   ├── graphs.py
│   ├── dns.py
│   ├── process.py
│   ├── reporting.py
│   └── ai.py            # Prototype module; excluded from active docs / reserved for Future Scope
└── data/
    ├── Auth/
    ├── Flows/
    ├── DNS/
    ├── Proc/
    └── RedTeam/
```

## Expected Dataset Layout

Place the LANL files under your configured dataset directory (default in `app.py` is `D:\Teja\Semester 8\Major Project Phase II\Log Analysis Project\data`):

- `Auth/*.csv` — 9 columns: `time`, `src_user_dom`, `dest_user_dom`, `src_comp`, `dest_comp`, `auth_type`, `login_type`, `auth_orient`, `status`
- `RedTeam/redteam.csv` — 4 columns: `time`, `user`, `src_comp`, `dest_comp`
- `Flows/*.txt` — 9 columns: `time`, `dur`, `src`, `src_port`, `dest`, `dest_port`, `proto`, `pkts`, `byte_count`
- `DNS/*.txt` — 3 columns: `time`, `src`, `dest`
- `Proc/*.txt` — 5 columns: `time`, `user`, `computer`, `process_name`, `event_type`

## Installation & Usage

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   *(Ensure `kaleido` is installed if you export Plotly heatmaps inside PDF reports.)*
2. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```
3. In the sidebar, verify the **Dataset Path**, click **Load All Data**, and navigate across the analysis modules or **Generate Report**.

## Limitations

- **Batch Processing:** Operates on static log files rather than live streaming ingestion.
- **Memory Constraints:** Pandas DataFrames and Streamlit session state require datasets to fit in local RAM.
- **Static Thresholds:** Deterministic anomaly checks rely on configured rules and sampling limits (`nrows`).

## Future Scope

- Real-time log streaming pipelines (e.g., Kafka)
- Supervised/unsupervised ML and AI threat prediction models (including the Random Forest prototype)
- External Threat Intelligence API and GeoIP enrichment
- Automated alerting and containment workflows