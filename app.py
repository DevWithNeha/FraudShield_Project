# import streamlit as st
# import pandas as pd
# import numpy as np
# import joblib

# # -----------------------------------------------------------------------------
# # PAGE CONFIGURATION
# # -----------------------------------------------------------------------------
# st.set_page_config(
#     page_title="FraudShield | Enterprise Fraud Intelligence",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # -----------------------------------------------------------------------------
# # ENTERPRISE FINTECH CSS STYLING
# # -----------------------------------------------------------------------------
# st.markdown("""
# <style>
#     @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

#     html, body, [class*="css"] {
#         font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
#     }

#     /* Main Workspace */
#     .stApp {
#         background-color: #090d16;
#         color: #e2e8f0;
#     }

#     /* Hide default Streamlit branding */
#     #MainMenu {visibility: hidden;}
#     footer {visibility: hidden;}

#     /* Sidebar Styling */
#     section[data-testid="stSidebar"] {
#         background-color: #0d1320;
#         border-right: 1px solid #1e293b;
#     }

#     /* Top Header Bar */
#     .top-header {
#         background: linear-gradient(180deg, #111827 0%, #0d1320 100%);
#         border: 1px solid #1e293b;
#         border-left: 4px solid #3b82f6;
#         border-radius: 10px;
#         padding: 22px 28px;
#         margin-bottom: 24px;
#     }
#     .header-title {
#         font-size: 24px;
#         font-weight: 700;
#         color: #f8fafc;
#         letter-spacing: -0.4px;
#         margin: 0;
#     }
#     .header-subtitle {
#         font-size: 13.5px;
#         color: #94a3b8;
#         margin-top: 4px;
#     }
#     .status-pill {
#         display: inline-block;
#         background-color: rgba(16, 185, 129, 0.12);
#         color: #34d399;
#         border: 1px solid rgba(16, 185, 129, 0.3);
#         font-size: 11.5px;
#         font-weight: 600;
#         padding: 3px 10px;
#         border-radius: 20px;
#         margin-bottom: 8px;
#         letter-spacing: 0.5px;
#     }

#     /* KPI Metric Cards */
#     .kpi-card {
#         background-color: #0f1623;
#         border: 1px solid #1e293b;
#         border-radius: 10px;
#         padding: 18px 20px;
#         transition: border-color 0.2s ease;
#     }
#     .kpi-card:hover {
#         border-color: #334155;
#     }
#     .kpi-label {
#         font-size: 12px;
#         font-weight: 600;
#         color: #64748b;
#         text-transform: uppercase;
#         letter-spacing: 0.7px;
#         margin-bottom: 6px;
#     }
#     .kpi-value {
#         font-size: 24px;
#         font-weight: 700;
#         color: #f1f5f9;
#     }
#     .kpi-sub {
#         font-size: 12px;
#         color: #38bdf8;
#         margin-top: 4px;
#     }

#     /* Section Containers */
#     .section-title {
#         font-size: 16px;
#         font-weight: 600;
#         color: #f1f5f9;
#         margin-bottom: 12px;
#         padding-bottom: 8px;
#         border-bottom: 1px solid #1e293b;
#     }

#     /* Risk Decision Banners */
#     .verdict-critical {
#         background: linear-gradient(90deg, rgba(153, 27, 27, 0.25) 0%, rgba(127, 29, 29, 0.15) 100%);
#         border: 1px solid #dc2626;
#         border-left: 5px solid #ef4444;
#         border-radius: 8px;
#         padding: 20px 24px;
#         margin-top: 16px;
#     }
#     .verdict-review {
#         background: linear-gradient(90deg, rgba(146, 64, 14, 0.25) 0%, rgba(120, 53, 15, 0.15) 100%);
#         border: 1px solid #d97706;
#         border-left: 5px solid #f59e0b;
#         border-radius: 8px;
#         padding: 20px 24px;
#         margin-top: 16px;
#     }
#     .verdict-safe {
#         background: linear-gradient(90deg, rgba(6, 95, 70, 0.25) 0%, rgba(6, 78, 59, 0.15) 100%);
#         border: 1px solid #059669;
#         border-left: 5px solid #10b981;
#         border-radius: 8px;
#         padding: 20px 24px;
#         margin-top: 16px;
#     }
#     .verdict-heading {
#         font-size: 17px;
#         font-weight: 700;
#         margin-bottom: 4px;
#     }
#     .verdict-desc {
#         font-size: 13.5px;
#         color: #cbd5e1;
#     }

#     /* Primary & Secondary Buttons */
#     .stButton > button {
#         background-color: #2563eb;
#         color: #ffffff;
#         font-weight: 600;
#         font-size: 13.5px;
#         border: 1px solid #3b82f6;
#         border-radius: 6px;
#         padding: 9px 18px;
#         width: 100%;
#         transition: all 0.2s ease;
#     }
#     .stButton > button:hover {
#         background-color: #1d4ed8;
#         border-color: #60a5fa;
#     }

#     /* Tabs Styling */
#     .stTabs [data-baseweb="tab-list"] {
#         gap: 8px;
#         border-bottom: 1px solid #1e293b;
#     }
#     .stTabs [data-baseweb="tab"] {
#         background-color: transparent;
#         color: #94a3b8;
#         font-weight: 500;
#         font-size: 14px;
#         padding: 10px 18px;
#     }
#     .stTabs [aria-selected="true"] {
#         color: #f8fafc !important;
#         border-bottom: 2px solid #3b82f6 !important;
#     }
# </style>
# """, unsafe_allow_html=True)

# # -----------------------------------------------------------------------------
# # LOAD PRODUCTION ASSETS
# # -----------------------------------------------------------------------------
# @st.cache_resource
# def load_production_pipeline():
#     model = joblib.load("fraud_model.pkl")
#     scaler = joblib.load("scaler.pkl")
#     return model, scaler

# model, scaler = load_production_pipeline()

# # -----------------------------------------------------------------------------
# # SIDEBAR: ENGINE CONFIGURATION & THRESHOLD CONTROLS
# # -----------------------------------------------------------------------------
# with st.sidebar:
#     st.markdown("### FRAUDSHIELD CORE")
#     st.caption("Payment Anomaly & Risk Intelligence Engine")
#     st.divider()

#     st.markdown("**Risk Policy Thresholds**")
#     block_threshold = st.slider(
#         "Auto-Block Fraud Threshold (%)",
#         min_value=30,
#         max_value=95,
#         value=50,
#         help="Transactions exceeding this probability are flagged as fraudulent."
#     )
#     review_threshold = st.slider(
#         "Manual Review Threshold (%)",
#         min_value=10,
#         max_value=block_threshold - 5,
#         value=25,
#         help="Transactions between Review and Block thresholds trigger 2FA/OTP verification."
#     )

#     st.divider()
#     st.markdown("**Production Model Telemetry**")
#     st.markdown("""
#     - **Classifier:** XGBoost Gradient Boosted Trees
#     - **Input Vector:** 28 PCA Components + Normalized Amount
#     - **Feature Normalization:** Z-Score StandardScaler
#     - **Training Corpus:** 284,807 European Cardholder Transactions
#     - **Class Balancing:** Stratified 50% Majority Undersampling
#     """)

# # -----------------------------------------------------------------------------
# # HEADER & EXECUTIVE KPI STRIP
# # -----------------------------------------------------------------------------
# st.markdown("""
# <div class="top-header">
#     <div class="status-pill">ENGINE ONLINE • REAL-TIME INFERENCE ACTIVE</div>
#     <div class="header-title">FraudShield Enterprise Risk & Fraud Detection</div>
#     <div class="header-subtitle">Automated anomaly detection, behavioral vector scoring, and batch transaction auditing</div>
# </div>
# """, unsafe_allow_html=True)

# k1, k2, k3, k4 = st.columns(4)
# with k1:
#     st.markdown("""
#     <div class="kpi-card">
#         <div class="kpi-label">Classification Accuracy</div>
#         <div class="kpi-value">99.94%</div>
#         <div class="kpi-sub">Validated on holdout test split</div>
#     </div>
#     """, unsafe_allow_html=True)
# with k2:
#     st.markdown("""
#     <div class="kpi-card">
#         <div class="kpi-label">ROC-AUC Discrimination</div>
#         <div class="kpi-value">0.93</div>
#         <div class="kpi-sub">High class separation capability</div>
#     </div>
#     """, unsafe_allow_html=True)
# with k3:
#     st.markdown("""
#     <div class="kpi-card">
#         <div class="kpi-label">Harmonic F1-Score</div>
#         <div class="kpi-value">0.87</div>
#         <div class="kpi-sub">Balanced precision-recall profile</div>
#     </div>
#     """, unsafe_allow_html=True)
# with k4:
#     st.markdown("""
#     <div class="kpi-card">
#         <div class="kpi-label">Active Policy Cutoff</div>
#         <div class="kpi-value">{0}%</div>
#         <div class="kpi-sub">Configurable via Risk Policy</div>
#     </div>
#     """.format(block_threshold), unsafe_allow_html=True)

# st.write("")

# # -----------------------------------------------------------------------------
# # NAVIGATION WORKSPACES
# # -----------------------------------------------------------------------------
# tab1, tab2, tab3 = st.tabs([
#     "Single Transaction Scoring",
#     "Batch Ledger Audit",
#     "Model Benchmarks & Architecture"
# ])

# # =============================================================================
# # TAB 1: SINGLE TRANSACTION REAL-TIME SCORING
# # =============================================================================
# with tab1:
#     if "v_vals" not in st.session_state:
#         st.session_state.v_vals = [0.0] * 28
#         st.session_state.amt = 125.00

#     st.markdown('<div class="section-title">Transaction Vector Input</div>', unsafe_allow_html=True)

#     # Preset Transaction Profiles
#     b1, b2, b3, b4 = st.columns([1.2, 1.2, 1.2, 2.4])
#     with b1:
#         if st.button("Populate Standard Profile"):
#             st.session_state.v_vals = [
#                 -1.3598, -0.0728, 2.5363, 1.3782, -0.3383, 0.4624, 0.2396,
#                 0.0987, 0.3638, 0.0908, -0.5516, -0.6178, -0.9914, -0.3112,
#                 1.4682, -0.4704, 0.2080, 0.0258, 0.4040, 0.2514, -0.0183,
#                 0.2778, -0.1105, 0.0669, 0.1285, -0.1891, 0.1336, -0.0211
#             ]
#             st.session_state.amt = 149.62
#             st.rerun()
#     with b2:
#         if st.button("Populate High-Risk Anomaly"):
#             st.session_state.v_vals = [
#                 -2.3122, 1.9520, -1.6099, 3.9979, -0.5222, -1.4265, -2.5374,
#                 1.3917, -2.7701, -2.7723, 3.2020, -2.8999, -0.5952, -4.2893,
#                 0.3897, -1.1407, -2.8301, -0.0168, 0.4170, 0.1269, 0.5172,
#                 -0.0350, -0.4652, 0.3202, 0.0445, 0.1778, 0.2611, -0.1433
#             ]
#             st.session_state.amt = 0.00
#             st.rerun()
#     with b3:
#         if st.button("Reset Parameters"):
#             st.session_state.v_vals = [0.0] * 28
#             st.session_state.amt = 0.00
#             st.rerun()

#     st.write("")
#     amt_col, info_col = st.columns([1, 2.5])
#     with amt_col:
#         amount = st.number_input(
#             "Transaction Amount (USD)",
#             min_value=0.0,
#             value=float(st.session_state.amt),
#             step=10.0,
#             format="%.2f"
#         )
#     with info_col:
#         st.caption(
#             "Note: V1–V28 represent orthogonal Principal Component Analysis (PCA) vectors derived from "
#             "tokenized cardholder metadata, merchant category codes, and behavioral velocity features."
#         )

#     with st.expander("PCA Feature Vector Matrix (V1 – V28)", expanded=True):
#         cols = st.columns(4)
#         v_features = []
#         for i in range(1, 29):
#             val = cols[(i - 1) % 4].number_input(
#                 f"V{i}",
#                 value=float(st.session_state.v_vals[i - 1]),
#                 format="%.4f",
#                 key=f"pca_v_{i}"
#             )
#             v_features.append(val)

#     st.write("")
#     if st.button("Execute Risk Evaluation"):
#         scaled_amount = scaler.transform([[amount]])[0][0]
#         input_vector = np.array([v_features + [scaled_amount]])
#         fraud_prob = float(model.predict_proba(input_vector)[0][1])
#         risk_pct = fraud_prob * 100

#         st.markdown('<div class="section-title">Risk Assessment & Decision Output</div>', unsafe_allow_html=True)
#         st.progress(min(max(fraud_prob, 0.0), 1.0))

#         # Three-Tier Banking Decision Engine
#         if risk_pct >= block_threshold:
#             st.markdown(f"""
#             <div class="verdict-critical">
#                 <div class="verdict-heading" style="color: #f87171;">CRITICAL RISK — TRANSACTION BLOCKED</div>
#                 <div class="verdict-desc">
#                     Computed Fraud Probability: <strong>{risk_pct:.2f}%</strong> (Exceeds auto-block policy threshold of {block_threshold}%).<br>
#                     Recommended Action: Decline authorization immediately and place temporary hold on card credentials.
#                 </div>
#             </div>
#             """, unsafe_allow_html=True)
#         elif risk_pct >= review_threshold:
#             st.markdown(f"""
#             <div class="verdict-review">
#                 <div class="verdict-heading" style="color: #fbbf24;">ELEVATED RISK — STEP-UP AUTHENTICATION REQUIRED</div>
#                 <div class="verdict-desc">
#                     Computed Fraud Probability: <strong>{risk_pct:.2f}%</strong> (Falls within manual/2FA review band of {review_threshold}%–{block_threshold}%).<br>
#                     Recommended Action: Trigger out-of-band OTP verification or cardholder push notification before settlement.
#                 </div>
#             </div>
#             """, unsafe_allow_html=True)
#         else:
#             st.markdown(f"""
#             <div class="verdict-safe">
#                 <div class="verdict-heading" style="color: #34d399;">LOW RISK — TRANSACTION APPROVED</div>
#                 <div class="verdict-desc">
#                     Computed Fraud Probability: <strong>{risk_pct:.2f}%</strong> (Within normal behavioral baseline below {review_threshold}%).<br>
#                     Recommended Action: Authorize settlement normally.
#                 </div>
#             </div>
#             """, unsafe_allow_html=True)

#         # Feature Anomaly Attribution Chart
#         st.write("")
#         st.markdown("**Top Deviating PCA Components in Current Transaction**")
#         feature_names = [f"V{i}" for i in range(1, 29)]
#         deviations = pd.DataFrame({
#             "Component": feature_names,
#             "Absolute Magnitude": np.abs(v_features)
#         }).sort_values(by="Absolute Magnitude", ascending=False).head(8)
#         st.bar_chart(deviations.set_index("Component"), height=220)

# # =============================================================================
# # TAB 2: BATCH LEDGER AUDIT
# # =============================================================================
# with tab2:
#     st.markdown('<div class="section-title">Bulk Transaction Settlement Audit</div>', unsafe_allow_html=True)
#     st.write("Upload a transaction batch file (CSV format containing V1–V28 and Amount columns) to run automated anomaly screening.")

#     uploaded_file = st.file_uploader("Select CSV Ledger File", type=["csv"])

#     if uploaded_file is not None:
#         raw_df = pd.read_csv(uploaded_file)
#         required_cols = [f"V{i}" for i in range(1, 29)] + ["Amount"]

#         if not all(col in raw_df.columns for col in required_cols):
#             st.error("Schema Validation Error: Uploaded CSV must contain columns V1 through V28 and Amount.")
#         else:
#             proc_df = raw_df[required_cols].copy()
#             proc_df["Amount"] = scaler.transform(proc_df[["Amount"]])

#             probs = model.predict_proba(proc_df)[:, 1] * 100

#             def classify_risk(p):
#                 if p >= block_threshold:
#                     return "Blocked (Fraud)"
#                 elif p >= review_threshold:
#                     return "2FA Review"
#                 return "Approved"

#             audit_df = raw_df.copy()
#             audit_df.insert(0, "Risk_Decision", [classify_risk(p) for p in probs])
#             audit_df.insert(1, "Fraud_Probability (%)", np.round(probs, 2))

#             total_txns = len(audit_df)
#             blocked_count = int((probs >= block_threshold).sum())
#             review_count = int(((probs >= review_threshold) & (probs < block_threshold)).sum())
#             flagged_exposure = audit_df.loc[probs >= block_threshold, "Amount"].sum()

#             m1, m2, m3, m4 = st.columns(4)
#             m1.metric("Total Audited Records", f"{total_txns:,}")
#             m2.metric("Critical Frauds Blocked", f"{blocked_count:,}")
#             m3.metric("2FA Review Flagged", f"{review_count:,}")
#             m4.metric("Prevented Fraud Exposure", f"${flagged_exposure:,.2f}")

#             st.divider()
#             filter_option = st.selectbox(
#                 "Filter Audit Ledger View",
#                 ["All Transactions", "Blocked (Fraud) Only", "2FA Review & Blocked"]
#             )

#             if filter_option == "Blocked (Fraud) Only":
#                 display_df = audit_df[audit_df["Risk_Decision"] == "Blocked (Fraud)"]
#             elif filter_option == "2FA Review & Blocked":
#                 display_df = audit_df[audit_df["Risk_Decision"] != "Approved"]
#             else:
#                 display_df = audit_df

#             st.dataframe(display_df.head(200), use_container_width=True)

#             csv_export = audit_df.to_csv(index=False).encode("utf-8")
#             st.download_button(
#                 label="Export Complete Audit Report (CSV)",
#                 data=csv_export,
#                 file_name="fraudshield_audit_report.csv",
#                 mime="text/csv"
#             )

# # =============================================================================
# # TAB 3: MODEL BENCHMARKS & ARCHITECTURE
# # =============================================================================
# with tab3:
#     st.markdown('<div class="section-title">Algorithm Evaluation & Selection Matrix</div>', unsafe_allow_html=True)
#     st.write(
#         "Comparative evaluation across candidate supervised learning architectures trained on the European cardholder corpus. "
#         "XGBoost was selected for production deployment based on superior ROC-AUC discrimination and F1 balance."
#     )

#     benchmark_df = pd.DataFrame({
#         "Model Architecture": [
#             "Logistic Regression (Baseline)",
#             "Genetic Feature Selection + LR",
#             "Random Forest Ensemble",
#             "XGBoost Classifier (Production)"
#         ],
#         "Accuracy (%)": [99.89, 99.90, 99.94, 99.94],
#         "F1-Score": [0.82, 0.84, 0.85, 0.87],
#         "ROC-AUC": [0.88, 0.86, 0.90, 0.93],
#         "Deployment Status": ["Rejected", "Rejected", "Standby", "Active"]
#     })

#     st.dataframe(benchmark_df, use_container_width=True, hide_index=True)

#     st.write("")
#     st.markdown("**F1-Score & ROC-AUC Comparison**")
#     st.bar_chart(benchmark_df.set_index("Model Architecture")[["F1-Score", "ROC-AUC"]], height=280)



import os
import streamlit as st
import pandas as pd
import numpy as np
import joblib
from datetime import datetime

st.set_page_config(
    page_title="FraudShield | Enterprise Risk & Fraud Detection",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
    .stApp { background-color: #090d16; color: #e2e8f0; }
    #MainMenu, footer { visibility: hidden; }
    section[data-testid="stSidebar"] { background-color: #0d1320; border-right: 1px solid #1e293b; }

    .top-header {
        background: linear-gradient(180deg, #111827 0%, #0d1320 100%);
        border: 1px solid #1e293b; border-left: 4px solid #3b82f6;
        border-radius: 10px; padding: 20px 26px; margin-bottom: 22px;
    }
    .status-pill {
        display: inline-block; background-color: rgba(16, 185, 129, 0.12);
        color: #34d399; border: 1px solid rgba(16, 185, 129, 0.3);
        font-size: 11px; font-weight: 600; padding: 3px 10px;
        border-radius: 20px; margin-bottom: 8px; letter-spacing: 0.6px;
    }
    .header-title { font-size: 23px; font-weight: 700; color: #f8fafc; margin: 0; }
    .header-subtitle { font-size: 13.5px; color: #94a3b8; margin-top: 4px; }

    .kpi-card { background-color: #0f1623; border: 1px solid #1e293b; border-radius: 10px; padding: 16px 20px; }
    .kpi-label { font-size: 11.5px; font-weight: 600; color: #64748b; text-transform: uppercase; letter-spacing: 0.7px; }
    .kpi-value { font-size: 24px; font-weight: 700; color: #f1f5f9; margin-top: 4px; }
    .kpi-sub { font-size: 12px; color: #38bdf8; margin-top: 3px; }

    .section-title { font-size: 15.5px; font-weight: 600; color: #f1f5f9; margin-bottom: 12px; padding-bottom: 8px; border-bottom: 1px solid #1e293b; }

    .verdict-box { border-radius: 8px; padding: 18px 22px; margin-top: 12px; }
    .verdict-critical { background: rgba(153, 27, 27, 0.22); border: 1px solid #dc2626; border-left: 5px solid #ef4444; }
    .verdict-review { background: rgba(146, 64, 14, 0.22); border: 1px solid #d97706; border-left: 5px solid #f59e0b; }
    .verdict-safe { background: rgba(6, 95, 70, 0.22); border: 1px solid #059669; border-left: 5px solid #10b981; }

    .reason-chip {
        background-color: #131c2e; border: 1px solid #26334d; border-left: 3px solid #f59e0b;
        padding: 10px 14px; border-radius: 6px; margin-bottom: 8px; font-size: 13px; color: #e2e8f0;
    }
    .stButton > button {
        background-color: #2563eb; color: #ffffff; font-weight: 600; font-size: 13.5px;
        border: 1px solid #3b82f6; border-radius: 6px; padding: 9px 18px; width: 100%;
    }
    .stButton > button:hover { background-color: #1d4ed8; }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_engines():
    beh = joblib.load("behavioral_engine.pkl")
    kag = joblib.load("kaggle_pca_engine.pkl") if os.path.exists("kaggle_pca_engine.pkl") else None
    return beh, kag

beh_bundle, kag_bundle = load_engines()

def prepare_behavioral(df_raw):
    df = df_raw.copy()
    df["amount_to_avg_ratio"] = df["amount"] / (df["user_avg_amount"] + 1.0)
    df["is_night_txn"] = df["hour_of_day"].apply(lambda h: 1 if (0 <= h <= 5) else 0)
    df["high_velocity_flag"] = (df["txns_last_1hr"] >= 3).astype(int)
    df["risk_interaction"] = df["is_international"] * df["is_online"] * df["merchant_risk_score"]
    return df[beh_bundle["features"]]

def generate_reason_codes(row, prob):
    reasons = []
    ratio = row["amount"] / (row["user_avg_amount"] + 1.0)
    if ratio >= 4.0:
        reasons.append(f"RC-01 | Spending Velocity Spike: Amount is {ratio:.1f}x higher than cardholder baseline (${row['user_avg_amount']:.2f}).")
    if row["txns_last_1hr"] >= 4:
        reasons.append(f"RC-02 | Rapid Burst / Card Testing: {int(row['txns_last_1hr'])} attempts detected within 60 minutes.")
    if row["distance_from_home_km"] >= 300:
        reasons.append(f"RC-03 | Geographic Anomaly: Originated {row['distance_from_home_km']:.0f} km from registered home location.")
    if row["device_changed"] == 1 and row["is_online"] == 1:
        reasons.append("RC-04 | Unrecognized Device Fingerprint: Card-not-present checkout initiated from a new device.")
    if row["failed_cvv_attempts"] >= 1:
        reasons.append(f"RC-05 | Credential Enumeration Alert: {int(row['failed_cvv_attempts'])} prior failed CVV/PIN attempts.")
    if 0 <= row["hour_of_day"] <= 5 and row["amount"] > 300:
        reasons.append(f"RC-06 | Off-Hours Activity: High-value authorization requested at {int(row['hour_of_day']):02d}:00 hrs.")
    if not reasons:
        reasons.append("RC-00 | Normal Behavioral Baseline: Signals align with cardholder historical profile." if prob < 0.3 else "RC-08 | Multi-Factor Behavioral Drift detected across telemetry signals.")
    return reasons

with st.sidebar:
    st.markdown("### FRAUDSHIELD CORE")
    st.caption("Dual-Schema Payment Risk Engine")
    st.divider()

    st.markdown("**Authorization Policy Thresholds**")
    block_cutoff = st.slider("Auto-Decline Threshold (%)", 40, 95, 65)
    review_cutoff = st.slider("Step-Up 2FA Threshold (%)", 15, block_cutoff - 10, 30)

    st.divider()
    st.markdown("**Active ML Pipelines**")
    st.markdown(f"""
    - **Behavioral XGBoost:** Active (14 Features)
    - **PCA Vector XGBoost (V1–V28):** {"Active (29 Features)" if kag_bundle else "Standby"}
    - **Normalization:** StandardScaler
    """)

st.markdown("""
<div class="top-header">
    <div class="status-pill">DUAL-ENGINE ONLINE • AUTO-SCHEMA DETECTION ACTIVE</div>
    <div class="header-title">FraudShield Payment Risk & Anomaly Intelligence</div>
    <div class="header-subtitle">Supports both real-time behavioral card telemetry and raw anonymized PCA (V1–V28) settlement logs</div>
</div>
""", unsafe_allow_html=True)

if "audit_log" not in st.session_state:
    st.session_state.audit_log = []

m1, m2, m3, m4 = st.columns(4)
with m1:
    st.markdown('<div class="kpi-card"><div class="kpi-label">Classifier Architecture</div><div class="kpi-value">XGBoost</div><div class="kpi-sub">Gradient Boosted Trees</div></div>', unsafe_allow_html=True)
with m2:
    st.markdown('<div class="kpi-card"><div class="kpi-label">Supported Schemas</div><div class="kpi-value">Dual Mode</div><div class="kpi-sub">Behavioral + V1–V28 PCA</div></div>', unsafe_allow_html=True)
with m3:
    st.markdown(f'<div class="kpi-card"><div class="kpi-label">Auto-Block Cutoff</div><div class="kpi-value">{block_cutoff}%</div><div class="kpi-sub">2FA Review at {review_cutoff}%</div></div>', unsafe_allow_html=True)
with m4:
    st.markdown(f'<div class="kpi-card"><div class="kpi-label">Session Evaluations</div><div class="kpi-value">{len(st.session_state.audit_log)}</div><div class="kpi-sub">Live decisions logged</div></div>', unsafe_allow_html=True)

st.write("")

tab1, tab2, tab3 = st.tabs([
    "Raw CSV Batch Screening & Filtering",
    "Real-Time Single Transaction Check",
    "Decision Ledger & Feature Importance"
])

# =============================================================================
# TAB 1: RAW DATA CSV UPLOAD & FILTERING (SUPPORTS V1-V28 + BEHAVIORAL)
# =============================================================================
with tab1:
    st.markdown('<div class="section-title">Raw Transaction Ledger Screening & Fraud Filtering</div>', unsafe_allow_html=True)
    st.write("Upload any raw transaction CSV file—including Kaggle PCA datasets (**Time, V1–V28, Amount**) or live banking behavioral logs. The engine automatically detects the schema, scores every row, and filters fraudulent records.")

    uploaded = st.file_uploader("Upload Raw Transaction CSV File", type=["csv"])

    if uploaded is not None:
        raw_df = pd.read_csv(uploaded)
        pca_cols = [f"V{i}" for i in range(1, 29)] + ["Amount"]
        beh_cols = [
            "amount", "user_avg_amount", "hour_of_day", "distance_from_home_km",
            "txns_last_1hr", "is_international", "is_online", "merchant_risk_score",
            "device_changed", "failed_cvv_attempts"
        ]

        # Auto-Detect Schema: PCA (V1-V28) vs Behavioral
        if all(c in raw_df.columns for c in pca_cols):
            if kag_bundle is None:
                st.error("PCA model file (kaggle_pca_engine.pkl) not found. Ensure creditcard.csv is in the project folder and run train_model.py.")
                st.stop()

            st.success("Schema Detected: Anonymized PCA Vector Format (V1–V28 + Amount). Dropping non-predictive 'Time' column and scaling 'Amount'...")
            proc_df = raw_df[pca_cols].copy()
            proc_df["Amount"] = kag_bundle["scaler"].transform(proc_df[["Amount"]])
            probs = kag_bundle["model"].predict_proba(proc_df)[:, 1] * 100
            amt_col_name = "Amount"

        elif all(c in raw_df.columns for c in beh_cols):
            st.success("Schema Detected: Real-Time Banking Behavioral Format (10 Raw Signals -> 14 Engineered Features).")
            X_beh = prepare_behavioral(raw_df)
            X_beh_scaled = beh_bundle["scaler"].transform(X_beh)
            probs = beh_bundle["model"].predict_proba(X_beh_scaled)[:, 1] * 100
            amt_col_name = "amount"

        else:
            st.error("Unrecognized CSV Schema. Upload either a dataset with V1–V28 & Amount columns, or behavioral transaction columns.")
            st.stop()

        decisions = [
            "DECLINED (FRAUD)" if p >= block_cutoff else ("CHALLENGE (2FA)" if p >= review_cutoff else "APPROVED")
            for p in probs
        ]

        result_df = raw_df.copy()
        result_df.insert(0, "Risk_Decision", decisions)
        result_df.insert(1, "Fraud_Probability (%)", np.round(probs, 2))

        total_rows = len(result_df)
        fraud_rows = decisions.count("DECLINED (FRAUD)")
        review_rows = decisions.count("CHALLENGE (2FA)")
        approved_rows = decisions.count("APPROVED")
        prevented_amt = result_df.loc[result_df["Risk_Decision"] == "DECLINED (FRAUD)", amt_col_name].sum()

        c1, c2, c3, c4, c5 = st.columns(5)
        c1.metric("Total Scanned", f"{total_rows:,}")
        c2.metric("Frauds Filtered", f"{fraud_rows:,}")
        c3.metric("2FA Flagged", f"{review_rows:,}")
        c4.metric("Approved Normal", f"{approved_rows:,}")
        c5.metric("Prevented Exposure", f"${prevented_amt:,.2f}")

        st.divider()
        f1, f2 = st.columns([2, 1])
        with f1:
            filter_mode = st.selectbox(
                "Filter Scanned Transactions",
                [
                    "Show Fraudulent Transactions Only (DECLINED)",
                    "Show Flagged Transactions (DECLINED + 2FA CHALLENGE)",
                    "Show Approved Normal Transactions Only",
                    "Show All Transactions"
                ]
            )
        with f2:
            min_prob_filter = st.slider("Minimum Risk Score Filter (%)", 0, 100, 0)

        filtered_df = result_df[result_df["Fraud_Probability (%)"] >= min_prob_filter]
        if filter_mode == "Show Fraudulent Transactions Only (DECLINED)":
            filtered_df = filtered_df[filtered_df["Risk_Decision"] == "DECLINED (FRAUD)"]
        elif filter_mode == "Show Flagged Transactions (DECLINED + 2FA CHALLENGE)":
            filtered_df = filtered_df[filtered_df["Risk_Decision"] != "APPROVED"]
        elif filter_mode == "Show Approved Normal Transactions Only":
            filtered_df = filtered_df[filtered_df["Risk_Decision"] == "APPROVED"]

        st.write(f"Displaying **{len(filtered_df):,}** matching records:")
        st.dataframe(filtered_df.head(500), use_container_width=True)

        dl1, dl2 = st.columns(2)
        with dl1:
            st.download_button(
                "Download Filtered Records (CSV)",
                filtered_df.to_csv(index=False).encode("utf-8"),
                "filtered_fraud_records.csv",
                "text/csv"
            )
        with dl2:
            st.download_button(
                "Download Full Audited Dataset (CSV)",
                result_df.to_csv(index=False).encode("utf-8"),
                "full_audited_ledger.csv",
                "text/csv"
            )

# =============================================================================
# TAB 2: REAL-TIME SINGLE TRANSACTION SCORING
# =============================================================================
with tab2:
    st.markdown('<div class="section-title">Single Transaction Authorization Check</div>', unsafe_allow_html=True)

    p1, p2, p3, p4 = st.columns(4)
    if "form_state" not in st.session_state:
        st.session_state.form_state = {
            "amount": 85.0, "user_avg": 110.0, "hour": 14, "dist": 6.5,
            "vel": 1, "intl": "Domestic", "channel": "In-Store (POS Chip)",
            "merchant": "Low Risk (Groceries / Utilities / Retail)",
            "device": "Known Trusted Device", "cvv": 0
        }

    with p1:
        if st.button("Profile: Standard Purchase"):
            st.session_state.form_state = {
                "amount": 74.50, "user_avg": 95.0, "hour": 15, "dist": 4.2,
                "vel": 1, "intl": "Domestic", "channel": "In-Store (POS Chip)",
                "merchant": "Low Risk (Groceries / Utilities / Retail)",
                "device": "Known Trusted Device", "cvv": 0
            }
            st.rerun()
    with p2:
        if st.button("Profile: Account Takeover"):
            st.session_state.form_state = {
                "amount": 2450.00, "user_avg": 120.0, "hour": 2, "dist": 45.0,
                "vel": 2, "intl": "Domestic", "channel": "Online (Card-Not-Present)",
                "merchant": "High Risk (Electronics / Crypto / Wire)",
                "device": "New / Unrecognized Device", "cvv": 1
            }
            st.rerun()
    with p3:
        if st.button("Profile: Card Testing Burst"):
            st.session_state.form_state = {
                "amount": 4.99, "user_avg": 140.0, "hour": 3, "dist": 12.0,
                "vel": 9, "intl": "International", "channel": "Online (Card-Not-Present)",
                "merchant": "Medium Risk (Travel / Digital Goods)",
                "device": "Known Trusted Device", "cvv": 3
            }
            st.rerun()
    with p4:
        if st.button("Profile: Impossible Travel"):
            st.session_state.form_state = {
                "amount": 980.00, "user_avg": 130.0, "hour": 19, "dist": 2850.0,
                "vel": 4, "intl": "International", "channel": "In-Store (POS Chip)",
                "merchant": "High Risk (Electronics / Crypto / Wire)",
                "device": "Known Trusted Device", "cvv": 0
            }
            st.rerun()

    st.write("")
    fs = st.session_state.form_state
    col1, col2, col3 = st.columns(3)
    with col1:
        amount = st.number_input("Transaction Amount ($)", min_value=0.5, value=float(fs["amount"]), step=10.0)
        user_avg = st.number_input("Cardholder 30-Day Avg Spend ($)", min_value=1.0, value=float(fs["user_avg"]), step=10.0)
        hour_of_day = st.slider("Transaction Hour (24h)", 0, 23, int(fs["hour"]))
    with col2:
        distance_km = st.number_input("Distance from Home (km)", min_value=0.0, value=float(fs["dist"]), step=10.0)
        txns_1hr = st.number_input("Transactions in Last 1 Hour", min_value=0, max_value=30, value=int(fs["vel"]))
        failed_cvv = st.selectbox("Prior Failed CVV / PIN Attempts", [0, 1, 2, 3], index=int(fs["cvv"]))
    with col3:
        channel_opt = st.selectbox("Payment Channel", ["In-Store (POS Chip)", "Online (Card-Not-Present)"], index=0 if fs["channel"] == "In-Store (POS Chip)" else 1)
        intl_opt = st.selectbox("Geography", ["Domestic", "International"], index=0 if fs["intl"] == "Domestic" else 1)
        merchant_opt = st.selectbox(
            "Merchant Risk Tier",
            ["Low Risk (Groceries / Utilities / Retail)", "Medium Risk (Travel / Digital Goods)", "High Risk (Electronics / Crypto / Wire)"],
            index=["Low Risk (Groceries / Utilities / Retail)", "Medium Risk (Travel / Digital Goods)", "High Risk (Electronics / Crypto / Wire)"].index(fs["merchant"])
        )
        device_opt = st.selectbox("Device Status", ["Known Trusted Device", "New / Unrecognized Device"], index=0 if fs["device"] == "Known Trusted Device" else 1)

    if st.button("Evaluate Transaction Authorization"):
        merchant_map = {"Low Risk (Groceries / Utilities / Retail)": 1, "Medium Risk (Travel / Digital Goods)": 2, "High Risk (Electronics / Crypto / Wire)": 3}
        raw_record = pd.DataFrame([{
            "amount": amount, "user_avg_amount": user_avg, "hour_of_day": hour_of_day,
            "distance_from_home_km": distance_km, "txns_last_1hr": txns_1hr,
            "is_international": 1 if intl_opt == "International" else 0,
            "is_online": 1 if channel_opt == "Online (Card-Not-Present)" else 0,
            "merchant_risk_score": merchant_map[merchant_opt],
            "device_changed": 1 if device_opt == "New / Unrecognized Device" else 0,
            "failed_cvv_attempts": failed_cvv
        }])

        X_eng = prepare_behavioral(raw_record)
        X_scaled = beh_bundle["scaler"].transform(X_eng)
        prob = float(beh_bundle["model"].predict_proba(X_scaled)[0][1])
        risk_pct = prob * 100

        decision = "DECLINED (FRAUD)" if risk_pct >= block_cutoff else ("CHALLENGE (2FA)" if risk_pct >= review_cutoff else "APPROVED")
        st.session_state.audit_log.insert(0, {
            "Timestamp": datetime.now().strftime("%H:%M:%S"),
            "Amount": f"${amount:,.2f}", "Channel": "Online" if raw_record["is_online"][0] == 1 else "POS",
            "Geo": intl_opt, "Risk Score": f"{risk_pct:.2f}%", "Decision": decision
        })

        r1, r2 = st.columns([1.2, 1])
        with r1:
            st.progress(min(max(prob, 0.0), 1.0))
            if decision == "DECLINED (FRAUD)":
                st.markdown(f'<div class="verdict-box verdict-critical"><strong style="color:#f87171;">AUTHORIZATION DECLINED — CRITICAL FRAUD RISK ({risk_pct:.2f}%)</strong><br><span style="font-size:13px;">Transaction blocked automatically and card placed on temporary hold.</span></div>', unsafe_allow_html=True)
            elif decision == "CHALLENGE (2FA)":
                st.markdown(f'<div class="verdict-box verdict-review"><strong style="color:#fbbf24;">STEP-UP VERIFICATION REQUIRED ({risk_pct:.2f}%)</strong><br><span style="font-size:13px;">Out-of-band 3D-Secure OTP challenge triggered before settlement.</span></div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="verdict-box verdict-safe"><strong style="color:#34d399;">AUTHORIZATION APPROVED ({risk_pct:.2f}%)</strong><br><span style="font-size:13px;">Transaction cleared within normal cardholder behavioral profile.</span></div>', unsafe_allow_html=True)
        with r2:
            for reason in generate_reason_codes(raw_record.iloc[0], prob):
                st.markdown(f'<div class="reason-chip">{reason}</div>', unsafe_allow_html=True)

# =============================================================================
# TAB 3: LIVE LOGS & FEATURE IMPORTANCE
# =============================================================================
with tab3:
    st.markdown('<div class="section-title">Session Decision Ledger</div>', unsafe_allow_html=True)
    if st.session_state.audit_log:
        st.dataframe(pd.DataFrame(st.session_state.audit_log), use_container_width=True, hide_index=True)
    else:
        st.info("No single transactions evaluated in this session yet.")

    st.write("")
    st.markdown('<div class="section-title">Model Feature Importance</div>', unsafe_allow_html=True)
    c_left, c_right = st.columns(2)
    with c_left:
        st.caption("Behavioral Engine Feature Gain")
        imp_b = pd.DataFrame({"Feature": beh_bundle["features"], "Importance": beh_bundle["model"].feature_importances_}).sort_values(by="Importance", ascending=False)
        st.bar_chart(imp_b.set_index("Feature"), height=280)
    with c_right:
        if kag_bundle:
            st.caption("PCA Vector Engine (V1–V28) Top Feature Gain")
            imp_k = pd.DataFrame({"Feature": kag_bundle["features"], "Importance": kag_bundle["model"].feature_importances_}).sort_values(by="Importance", ascending=False).head(12)
            st.bar_chart(imp_k.set_index("Feature"), height=280)