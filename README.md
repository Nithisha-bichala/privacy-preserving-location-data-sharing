```markdown
# Privacy-Preserving Location Data Sharing Using Machine Learning

This repository is a runnable reference implementation demonstrating privacy-preserving approaches for sharing and using location data with machine learning. It contains:

- A synthetic trajectory generator (multiple users, per-user trajectories around a few meaningful POIs).
- Local Differential Privacy (LDP) noise injection (Laplace mechanism on latitude/longitude) to produce noisy location shares.
- A simple federated learning simulation (FedAvg) where clients train local classifiers and send model updates to a server; optional Gaussian noise is added to client updates for differential privacy.
- Central baseline training for comparison (train on raw, centralized data).
- Evaluation scripts that compare accuracy between:
  - Centralized model on raw data (upper-bound baseline)
  - Model trained on LDP-noisy shared data (local noise + centralized training)
  - Federated model aggregated from clients (with optional DP noise on updates)
- Utilities to visualize results and control privacy parameters (epsilon, noise scale), number of clients, rounds, etc.

This is a research/prototype/demo project, not production-ready. It is intended to be a starting point to explore trade-offs between privacy and utility for location-based ML tasks.

Quick start
1. Create and activate a Python virtual environment:
   python -m venv venv
   source venv/bin/activate  # macOS/Linux
   venv\Scripts\activate     # Windows

2. Install dependencies:
   pip install -r requirements.txt

3. Generate synthetic data (if not already present):
   python data/generate_synthetic.py

4. Run the train & evaluate pipeline:
   python app/train_and_evaluate.py

What you'll get
- A small synthetic dataset in data/ (CSV files)
- Printed evaluation metrics (accuracy, confusion matrices optionally saved)
- Optional plots saved into output/ (if matplotlib available)
- Saved model artifacts under models/ for inspection

Privacy approaches implemented
- Local DP (LDP): Laplace noise added independently to lat/lon coordinates on the device before sharing.
- Federated Learning + DP on updates: clients train local models and send model weights to the server, where FedAvg aggregates them. Gaussian noise can be added to updates for DP (user-tunable noise magnitude).
- Secret-sharing demonstration (simple additive sharing) included as a conceptual helper.

Extending this project
- Replace synthetic dataset with a real mobility dataset (be careful with legal / ethical restrictions).
- Use geo-indistinguishability (planar Laplace) for stronger LDP guarantees (current implementation uses independent Laplace on lat/lon).
- Use a stronger DP accountant (Moments Accountant) for tighter privacy accounting of federated DP.
- Replace simple linear models with sequence models (RNN/LSTM/Transformer) for real next-location prediction.
- Add secure aggregation (cryptographic) instead of naive averaging to avoid trusting the server with raw updates.

License & disclaimer
Educational code only — not for production privacy guarantees without formal analysis. Always consult a privacy expert before deploying any system that collects sensitive location data.
```# privacy-preserving-location-data-sharing
