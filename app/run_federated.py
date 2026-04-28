"""
Run Federated Learning on location dataset
"""

from app.data_loader import load_location_data
from app.federated import run_federated_learning
from sklearn.model_selection import train_test_split


def main():
    print("🚀 Starting Federated Learning...")

    # =========================
    # Load dataset
    # =========================
    df = load_location_data()

    # =========================
    # Prepare data
    # =========================
    X = df[["lat", "lon"]].values
    y = df["cluster_id"].values
    y = y % 3
    user_ids = df["user_id"].values

    # =========================
    # Train-Test Split
    # =========================
    X_train, X_test, y_train, y_test, u_train, _ = train_test_split(
        X,
        y,
        user_ids,
        test_size=0.2,
        random_state=42
    )

    # =========================
    # Run Federated Learning
    # =========================
    model = run_federated_learning(
        X_train,
        y_train,
        u_train,
        X_test,
        y_test,
        rounds=25
    )

    
    print("\n🎯 Training Completed!")
    print(f"Final Accuracy: {model.round_accuracies[-1]:.4f}")
    import os

    # Ensure output folder exists
    output_dir = os.path.join(os.path.dirname(__file__), "..", "output")
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "fed_result.txt")

    with open(output_path, "w") as f:
        f.write(str(model.round_accuracies[-1]))

    print(f"📁 Saved Federated Accuracy to {output_path}")

        # Save accuracy
    
# =========================
# Entry Point
# =========================
if __name__ == "__main__":
    main()