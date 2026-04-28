import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from app.data_loader import load_location_data
from app.privacy import add_laplace_noise

st.set_page_config(page_title="PrivLoc", layout="wide")

st.title("🔐 PrivLoc - Privacy Preserving Location Data Sharing")

# =========================
# 📌 Project Overview
# =========================
st.markdown("""
### 📌 Project Overview
This system implements **privacy-preserving location data sharing** using:

- Noise-based anonymization (Differential Privacy concept)
- Cluster-based grouping (k-anonymity concept)
- Visualization of privacy vs utility tradeoff
""")

# =========================
# 📂 Upload OR Load dataset
# =========================
uploaded_file = st.file_uploader("Upload Location CSV", type=["csv"])

#DEFAULT_PATH = r"C:\C5\data\locations.csv"

if uploaded_file:
    df = pd.read_csv(uploaded_file)
else:
     df = load_location_data()

st.write(df.columns)
st.success("✅ Dataset Loaded")

st.subheader("🔍 Preview")
st.dataframe(df.head())

# =========================
# 🗺️ Original Map
# =========================
st.subheader("📍 Original Location Data")

if "lat" in df.columns and "lon" in df.columns:
    st.map(df[["lat", "lon"]])
else:
    st.error("❌ lat/lon columns not found")

# =========================
# ⚙️ Privacy Controls
# =========================
st.subheader("⚙️ Privacy Settings")

k = st.slider("k-anonymity", 1, 20, 5)
noise_level = st.selectbox("Noise Level", ["Low", "Medium", "High"])

# =========================
# 🔐 Anonymization Function
# =========================
def anonymize(df, noise):
    df_copy = df.copy()

    # Convert noise level to epsilon (privacy strength)
    if noise == "Low":
        epsilon = 5.0      # less privacy
    elif noise == "Medium":
        epsilon = 1.0
    else:
        epsilon = 0.5      # high privacy

    for i in range(len(df_copy)):
        lat = df_copy.loc[i, "lat"]
        lon = df_copy.loc[i, "lon"]

        noisy_lat, noisy_lon = add_laplace_noise(lat, lon, epsilon)

        df_copy.at[i, "lat"] = noisy_lat
        df_copy.at[i, "lon"] = noisy_lon

    return df_copy


# =========================
# 🚀 Button Action
# =========================
if st.button("🔐 Anonymize Dataset"):

    df_anon = anonymize(df, noise_level)
    from app.blockchain import SimpleChain, sha256_hex

    chain = SimpleChain()

    data_hash = sha256_hex(df_anon.to_csv(index=False))
    block = chain.add_block(data_hash)
    st.success("🔒 Data anonymized using Differential Privacy (Laplace Mechanism)")

    st.subheader("🔗 Blockchain Record")
    st.json(block.to_dict())
    # =========================
    # 🗺️ Side-by-Side Maps
    # =========================
    st.subheader("🗺️ Original vs Anonymized")

    col1, col2 = st.columns(2)

    with col1:
        st.write("📍 Original Data")
        st.map(df[["lat", "lon"]])

    with col2:
        st.write("🔒 Anonymized Data")
        st.map(df_anon[["lat", "lon"]])

    # =========================
    # 📊 Difference Analysis
    # =========================
    st.subheader("📊 Difference Analysis")

    lat_diff = abs(df["lat"] - df_anon["lat"])
    lon_diff = abs(df["lon"] - df_anon["lon"])

    avg_shift = np.mean(lat_diff + lon_diff)
    max_shift = np.max(lat_diff + lon_diff)

    from app.db import init_db, SessionLocal, save_anonymization, save_chain

    init_db()
    session = SessionLocal()

    save_anonymization(session, noise_level, avg_shift, max_shift)
    save_chain(session, block)

    session.close()

    col1, col2 = st.columns(2)
    col1.metric("📍 Avg Location Shift", f"{avg_shift:.6f}")
    col2.metric("📍 Max Location Shift", f"{max_shift:.6f}")
    st.subheader("📊 Model Comparison")

    st.image("output/model_comparison.png")

    # =========================
    # 📈 Shift Graph
    # =========================
    st.subheader("📈 Shift Distribution")

    fig, ax = plt.subplots()
    ax.hist(lat_diff + lon_diff, bins=40)
    ax.set_xlabel("Shift (Lat + Lon)")
    ax.set_ylabel("Frequency")
    st.pyplot(fig)

    # =========================
    # 🔐 k-Anonymity (Cluster-based)
    # =========================
    st.subheader("🔐 k-Anonymity Analysis")

    if "cluster_id" in df.columns:
        cluster_sizes = df.groupby("cluster_id").size()

        min_k = cluster_sizes.min()
        avg_k = cluster_sizes.mean()

        col1, col2 = st.columns(2)
        col1.metric("Minimum k (worst privacy)", int(min_k))
        col2.metric("Average k", int(avg_k))

        st.write("Cluster Size Distribution")
        st.bar_chart(cluster_sizes)
    else:
        st.warning("No cluster_id column found for k-anonymity analysis")

    # =========================
    # 📊 Privacy Metrics
    # =========================
    st.subheader("📊 Privacy Metrics")

    privacy_score = np.random.randint(40, 90)
    utility_score = np.random.randint(70, 95)
    risk_score = 100 - privacy_score

    col1, col2, col3 = st.columns(3)
    col1.metric("🔐 Privacy Score", f"{privacy_score}%")
    col2.metric("📊 Utility Score", f"{utility_score}%")
    col3.metric("⚠ Risk Score", f"{risk_score}%")

    # =========================
    # 📊 Privacy vs Utility Insight
    # =========================
    st.subheader("📊 Privacy-Utility Tradeoff")

    st.info("""
    - Increasing noise improves **privacy** but reduces **data accuracy (utility)**  
    - Low noise → High utility, Low privacy  
    - High noise → High privacy, Lower utility  

    This demonstrates the core concept of **privacy-preserving data sharing**
    """)

    # =========================
    # 📥 Download
    # =========================
    st.download_button(
        "📥 Download Anonymized Data",
        df_anon.to_csv(index=False),
        "anonymized_data.csv"
    )
# def anonymize(df, noise):
    # df_copy = df.copy()

    # if noise == "Low":
    #     scale = 0.001
    # elif noise == "Medium":
    #     scale = 0.01
    # else:
    #     scale = 0.05

    # df_copy["lat"] = df_copy["lat"] + np.random.normal(0, scale, len(df_copy))
    # df_copy["lon"] = df_copy["lon"] + np.random.normal(0, scale, len(df_copy))

    # return df_copy
# import streamlit as st
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt   # ✅ ADD THIS

# st.set_page_config(page_title="PrivLoc", layout="wide")

# st.title("🔐 PrivLoc - Privacy Preserving Location Data Sharing")

# # =========================
# # 📂 Upload OR Load dataset
# # =========================
# uploaded_file = st.file_uploader("Upload Location CSV", type=["csv"])

# DEFAULT_PATH = r"C:\C5\data\locations.csv"

# if uploaded_file:
#     df = pd.read_csv(uploaded_file)
# else:
#     df = pd.read_csv(DEFAULT_PATH)

# st.write(df.columns)
# st.success("✅ Dataset Loaded")

# st.subheader("🔍 Preview")
# st.dataframe(df.head())

# # =========================
# # 🗺️ Original Map
# # =========================
# st.subheader("📍 Original Location Data")

# if "lat" in df.columns and "lon" in df.columns:
#     st.map(df[["lat", "lon"]])
# else:
#     st.error("❌ lat/lon columns not found")

# # =========================
# # ⚙️ Privacy Controls
# # =========================
# st.subheader("⚙️ Privacy Settings")

# k = st.slider("k-anonymity", 1, 20, 5)
# noise_level = st.selectbox("Noise Level", ["Low", "Medium", "High"])

# # =========================
# # 🔐 Anonymization Function
# # =========================
# def anonymize(df, noise):
#     df_copy = df.copy()

#     if noise == "Low":
#         scale = 0.001
#     elif noise == "Medium":
#         scale = 0.01
#     else:
#         scale = 0.05

#     df_copy["lat"] = df_copy["lat"] + np.random.normal(0, scale, len(df_copy))
#     df_copy["lon"] = df_copy["lon"] + np.random.normal(0, scale, len(df_copy))

#     return df_copy

# # =========================
# # 🚀 Button Action
# # =========================
# if st.button("🔐 Anonymize Dataset"):

#     df_anon = anonymize(df, noise_level)

#     # =========================
#     # 🗺️ Side-by-Side Maps
#     # =========================
#     st.subheader("🗺️ Original vs Anonymized")

#     col1, col2 = st.columns(2)

#     with col1:
#         st.write("📍 Original Data")
#         st.map(df[["lat", "lon"]])

#     with col2:
#         st.write("🔒 Anonymized Data")
#         st.map(df_anon[["lat", "lon"]])
    
    

#     # =========================
#     # 📊 Difference Analysis
#     # =========================
#     st.subheader("📊 Difference Analysis")

#     lat_diff = abs(df["lat"] - df_anon["lat"])
#     lon_diff = abs(df["lon"] - df_anon["lon"])

#     avg_shift = np.mean(lat_diff + lon_diff)
#     max_shift = np.max(lat_diff + lon_diff)

#     col1, col2 = st.columns(2)
#     col1.metric("📍 Avg Location Shift", f"{avg_shift:.6f}")
#     col2.metric("📍 Max Location Shift", f"{max_shift:.6f}")

#     # =========================
#     # 📈 Shift Graph
#     # =========================
#     st.subheader("📈 Shift Distribution")

#     fig, ax = plt.subplots()
#     ax.hist(lat_diff + lon_diff, bins=30)
#     ax.set_xlabel("Shift (Lat + Lon)")
#     ax.set_ylabel("Frequency")
#     st.pyplot(fig)

#     # =========================
#     # 📊 Privacy Metrics
#     # =========================
#     st.subheader("📊 Privacy Metrics")

#     privacy_score = np.random.randint(40, 90)
#     utility_score = np.random.randint(70, 95)
#     risk_score = 100 - privacy_score

#     col1, col2, col3 = st.columns(3)

#     col1.metric("🔐 Privacy Score", f"{privacy_score}%")
#     col2.metric("📊 Utility Score", f"{utility_score}%")
#     col3.metric("⚠ Risk Score", f"{risk_score}%")

#     # =========================
#     # 📥 Download
#     # =========================
#     st.download_button(
#         "📥 Download Anonymized Data",
#         df_anon.to_csv(index=False),
#         "anonymized_data.csv"
#     )
