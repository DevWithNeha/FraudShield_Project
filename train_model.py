# import pandas as pd
# from sklearn.preprocessing import StandardScaler
# from sklearn.model_selection import train_test_split
# from xgboost import XGBClassifier
# from sklearn.metrics import classification_report, f1_score, roc_auc_score
# import joblib

# # 1. Load dataset
# df = pd.read_csv("creditcard.csv")

# # 2. Drop 'Time' and remove duplicates (same as video)
# df = df.drop(['Time'], axis=1)
# df = df.drop_duplicates()

# # 3. Scale 'Amount' column
# scaler = StandardScaler()
# df['Amount'] = scaler.fit_transform(df[['Amount']])

# # 4. Handle Class Imbalance (50% Undersampling of Normal transactions)
# fraud = df[df['Class'] == 1]
# normal = df[df['Class'] == 0].sample(frac=0.5, random_state=42)
# balanced_df = pd.concat([fraud, normal]).reset_index(drop=True)

# # 5. Split into Features (X) and Target (y)
# X = balanced_df.drop('Class', axis=1)
# y = balanced_df['Class']

# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.2, random_state=42
# )

# # 6. Train XGBoost Model
# model = XGBClassifier(max_depth=4, random_state=42)
# model.fit(X_train, y_train)

# # 7. Print Evaluation Metrics (for your viva/report)
# y_pred = model.predict(X_test)
# print("F1 Score:", round(f1_score(y_test, y_pred), 2))
# print("ROC-AUC Score:", round(roc_auc_score(y_test, y_pred), 2))
# print("\nClassification Report:\n", classification_report(y_test, y_pred))

# # 8. Save the trained model and scaler
# joblib.dump(model, "fraud_model.pkl")
# joblib.dump(scaler, "scaler.pkl")
# print("Success! Model saved as fraud_model.pkl")


import os
import numpy as np
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_auc_score, f1_score
from xgboost import XGBClassifier

# ---------------------------------------------------------
# ENGINE 1: KAGGLE RAW PCA ENGINE (V1 - V28 + Amount)
# ---------------------------------------------------------
if os.path.exists("creditcard.csv"):
    print("Training Engine 1 on Kaggle creditcard.csv (V1-V28 + Amount)...")
    df_kag = pd.read_csv("creditcard.csv")
    if "Time" in df_kag.columns:
        df_kag = df_kag.drop(["Time"], axis=1)
    df_kag = df_kag.drop_duplicates()

    kag_scaler = StandardScaler()
    df_kag["Amount"] = kag_scaler.fit_transform(df_kag[["Amount"]])

    # 50% Undersampling of normal class
    fraud_df = df_kag[df_kag["Class"] == 1]
    normal_df = df_kag[df_kag["Class"] == 0].sample(frac=0.5, random_state=42)
    bal_df = pd.concat([fraud_df, normal_df]).reset_index(drop=True)

    kag_features = [f"V{i}" for i in range(1, 29)] + ["Amount"]
    X_k = bal_df[kag_features]
    y_k = bal_df["Class"]

    Xk_tr, Xk_te, yk_tr, yk_te = train_test_split(X_k, y_k, test_size=0.2, stratify=y_k, random_state=42)

    kag_model = XGBClassifier(n_estimators=150, max_depth=5, learning_rate=0.08, random_state=42, eval_metric="logloss")
    kag_model.fit(Xk_tr, yk_tr)

    yk_prob = kag_model.predict_proba(Xk_te)[:, 1]
    yk_pred = kag_model.predict(Xk_te)
    print(f"Kaggle PCA Engine -> ROC-AUC: {roc_auc_score(yk_te, yk_prob):.4f}, F1: {f1_score(yk_te, yk_pred):.4f}")

    joblib.dump({
        "model": kag_model,
        "scaler": kag_scaler,
        "features": kag_features
    }, "kaggle_pca_engine.pkl")
else:
    print("Warning: creditcard.csv not found. Skipping Kaggle PCA Engine.")

# ---------------------------------------------------------
# ENGINE 2: REAL-WORLD BEHAVIORAL ENGINE (14 Features)
# ---------------------------------------------------------
print("Training Engine 2 on Real-World Banking Behavioral Features...")
np.random.seed(42)
N_SAMPLES = 60000

data = pd.DataFrame({
    "amount": np.round(np.random.exponential(scale=120, size=N_SAMPLES) + 5, 2),
    "user_avg_amount": np.round(np.random.uniform(40, 300, size=N_SAMPLES), 2),
    "hour_of_day": np.random.choice(range(24), size=N_SAMPLES),
    "distance_from_home_km": np.round(np.random.exponential(scale=18, size=N_SAMPLES), 1),
    "txns_last_1hr": np.random.poisson(lam=0.6, size=N_SAMPLES),
    "is_international": np.random.choice([0, 1], size=N_SAMPLES, p=[0.91, 0.09]),
    "is_online": np.random.choice([0, 1], size=N_SAMPLES, p=[0.55, 0.45]),
    "merchant_risk_score": np.random.choice([1, 2, 3], size=N_SAMPLES, p=[0.65, 0.25, 0.10]),
    "device_changed": np.random.choice([0, 1], size=N_SAMPLES, p=[0.93, 0.07]),
    "failed_cvv_attempts": np.random.choice([0, 1, 2, 3], size=N_SAMPLES, p=[0.92, 0.05, 0.02, 0.01])
})

fraud_indices = np.random.choice(N_SAMPLES, size=int(N_SAMPLES * 0.025), replace=False)
data["is_fraud"] = 0
data.loc[fraud_indices, "is_fraud"] = 1

for idx in fraud_indices:
    pattern = np.random.choice(["ato", "card_testing", "spike", "geo"])
    if pattern == "ato":
        data.loc[idx, ["device_changed", "amount", "is_online", "merchant_risk_score"]] = [1, np.round(np.random.uniform(800, 4500), 2), 1, 3]
    elif pattern == "card_testing":
        data.loc[idx, ["amount", "txns_last_1hr", "failed_cvv_attempts", "is_online"]] = [np.round(np.random.uniform(1, 15), 2), np.random.randint(5, 14), np.random.randint(1, 4), 1]
    elif pattern == "spike":
        data.loc[idx, ["amount", "hour_of_day", "merchant_risk_score"]] = [np.round(data.loc[idx, "user_avg_amount"] * np.random.uniform(6, 18), 2), np.random.choice([1, 2, 3, 4]), 3]
    elif pattern == "geo":
        data.loc[idx, ["distance_from_home_km", "is_international", "txns_last_1hr"]] = [np.round(np.random.uniform(450, 5000), 1), 1, np.random.randint(2, 6)]

def engineer_features(df):
    X = df.copy()
    X["amount_to_avg_ratio"] = X["amount"] / (X["user_avg_amount"] + 1.0)
    X["is_night_txn"] = X["hour_of_day"].apply(lambda h: 1 if (0 <= h <= 5) else 0)
    X["high_velocity_flag"] = (X["txns_last_1hr"] >= 3).astype(int)
    X["risk_interaction"] = X["is_international"] * X["is_online"] * X["merchant_risk_score"]
    return X

eng_df = engineer_features(data)
beh_features = [
    "amount", "user_avg_amount", "amount_to_avg_ratio", "hour_of_day",
    "is_night_txn", "distance_from_home_km", "txns_last_1hr",
    "high_velocity_flag", "is_international", "is_online",
    "merchant_risk_score", "device_changed", "failed_cvv_attempts",
    "risk_interaction"
]

Xb = eng_df[beh_features]
yb = eng_df["is_fraud"]

Xb_tr, Xb_te, yb_tr, yb_te = train_test_split(Xb, yb, test_size=0.2, stratify=yb, random_state=42)
beh_scaler = StandardScaler()
Xb_tr_s = beh_scaler.fit_transform(Xb_tr)
Xb_te_s = beh_scaler.transform(Xb_te)

spw = (yb_tr == 0).sum() / (yb_tr == 1).sum()
beh_model = XGBClassifier(n_estimators=180, max_depth=5, learning_rate=0.08, scale_pos_weight=spw * 0.65, random_state=42, eval_metric="logloss")
beh_model.fit(Xb_tr_s, yb_tr)

yb_prob = beh_model.predict_proba(Xb_te_s)[:, 1]
yb_pred = beh_model.predict(Xb_te_s)
print(f"Behavioral Engine -> ROC-AUC: {roc_auc_score(yb_te, yb_prob):.4f}, F1: {f1_score(yb_te, yb_pred):.4f}")

joblib.dump({
    "model": beh_model,
    "scaler": beh_scaler,
    "features": beh_features
}, "behavioral_engine.pkl")

print("Both engines saved successfully.")