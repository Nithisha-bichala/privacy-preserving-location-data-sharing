import os
import pandas as pd


def load_location_data():
    """
    Load location dataset from data folder.
    """

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    DATA_DIR = os.path.join(BASE_DIR, "data")

    csv_files = [f for f in os.listdir(DATA_DIR) if f.endswith(".csv")]

    if not csv_files:
        raise FileNotFoundError("❌ No CSV file found in data folder")

    file_path = os.path.join(DATA_DIR, csv_files[0])
    print("✅ Loading dataset from:", file_path)

    df = pd.read_csv(file_path)

    # Validate required columns
    required_cols = ["user_id", "lat", "lon", "cluster_id"]

    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"❌ Missing column: {col}")

    return df
# import os
# import numpy as np
# import pandas as pd
# from sklearn.model_selection import train_test_split


# def load_data():
#     # Project root directory (C5)
#     BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
#     DATA_DIR = os.path.join(BASE_DIR, "data")

#     # Load CSV file
#     csv_files = [f for f in os.listdir(DATA_DIR) if f.endswith(".csv")]
#     if not csv_files:
#         raise FileNotFoundError("❌ No CSV file found in C5/data folder")

#     file_path = os.path.join(DATA_DIR, csv_files[0])
#     print("✅ Loading dataset from:", file_path)

#     df = pd.read_csv(file_path)

#     # ===== YOUR EXACT COLUMN NAMES =====
#     FEATURES = ["lat", "lon"]
#     LABEL = "cluster_id"
#     USER = "user_id"

#     # Column validation
#     for col in FEATURES + [LABEL, USER]:
#         if col not in df.columns:
#             raise ValueError(f"❌ Missing column in CSV: {col}")

#     # Extract values
#     X = df[FEATURES].values
#     y = df[LABEL].values
#     user_ids = df[USER].values

#     # Ensure labels start from 1 (required for some ML setups)
#     if y.min() == 0:
#         y = y + 1

#     # Train-test split
#     X_train, X_test, y_train, y_test, u_train, _ = train_test_split(
#         X,
#         y,
#         user_ids,
#         test_size=0.2,
#         random_state=42,
#         stratify=y
#     )

#     return X_train, y_train, u_train, X_test, y_test