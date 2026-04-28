# Privacy Preserving Location Data Sharing

## 📌 Project Overview

This project focuses on protecting sensitive location data using privacy-preserving techniques such as anonymization, federated learning, and blockchain.

It ensures that user location information can be used for analysis without revealing exact user identity.

---

## 🚀 Features

* 🔐 Location anonymization using noise addition
* 🌐 Federated learning (privacy-preserving model training)
* 🔗 Blockchain-based data integrity
* 📡 MQTT-based real-time data simulation
* 📊 Streamlit dashboard for visualization

---

## 🧰 Tech Stack

* Python
* FastAPI
* Streamlit
* Scikit-learn
* MQTT (Mosquitto)
* NumPy, Pandas

---

## ⚙️ How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run backend

```bash
uvicorn app.main:app --reload
```

### 3. Run Streamlit

```bash
streamlit run app/streamlit_app.py
```

### 4. (Optional) Run MQTT Simulation

```bash
python app/mqtt_subscriber.py
python device_simulator.py
```

---

## 📊 Output

* Model comparison graphs
* Privacy vs utility tradeoff
* Real-time anonymized location data

---

## 📌 Note

Large files like models and virtual environments are excluded using `.gitignore`.

---

## 🎯 Future Scope

* Real GPS device integration
* Advanced differential privacy
* Cloud deployment

---

## 👩‍💻 Author

Nithisha Bichala
