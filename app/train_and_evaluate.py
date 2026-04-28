import numpy as np
import matplotlib.pyplot as plt

from app.data_loader import load_location_data
from app.central import run_central_training
from app.federated import run_federated_learning
from sklearn.model_selection import train_test_split


# ---------------- Load Data ----------------
df = load_location_data()

X = df[["lat", "lon"]].values
y = df["cluster_id"].values.astype(int)
user_ids = df["user_id"].values

# Split
X_train, X_test, y_train, y_test, u_train, _ = train_test_split(
    X, y, user_ids, test_size=0.2, random_state=42
)

print("Unique labels (train):", np.unique(y_train))
print("Unique labels (test):", np.unique(y_test))


# ---------------- Central ----------------
print("\nCentral baseline")
central_model, central_acc = run_central_training(
    X_train, y_train, X_test, y_test
)


# ---------------- Federated ----------------
print("\nFederated learning")
fed_model = run_federated_learning(
    X_train, y_train, u_train,
    X_test, y_test,
    rounds=20
)


# ---------------- Plot ----------------
plt.figure()
plt.plot(fed_model.round_accuracies, marker="o")
plt.xlabel("Federated Rounds")
plt.ylabel("Accuracy")
plt.title("Federated Learning Accuracy per Round")
plt.grid(True)

# Save graph
import os
output_dir = os.path.join(os.path.dirname(__file__), "..", "output")
os.makedirs(output_dir, exist_ok=True)

plt.savefig(os.path.join(output_dir, "federated_accuracy_curve.png"))
plt.show()

# import numpy as np
# import matplotlib.pyplot as plt

# from data_loader import load_data
# from central import run_central_training
# from federated import run_federated_learning


# # ---------------- Load Data ----------------
# X, y, user_ids, X_test, y_test = load_data()

# # 🚨 HARD FIX: ensure labels are {1,2}
# y = y.astype(int)
# y_test = y_test.astype(int)

# print("Unique labels (train):", np.unique(y))
# print("Unique labels (test):", np.unique(y_test))


# # ---------------- Central ----------------
# print("\nCentral baseline")
# central_model, central_acc = run_central_training(
#     X, y, X_test, y_test
# )


# # ---------------- Federated ----------------
# print("\nFederated learning")
# fed_model = run_federated_learning(
#     X, y, user_ids,
#     X_test, y_test,
#     rounds=20
# )


# # ---------------- Plot ----------------
# plt.figure()
# plt.plot(fed_model.round_accuracies, marker="o")
# plt.xlabel("Federated Rounds")
# plt.ylabel("Accuracy")
# plt.title("Federated Learning Accuracy per Round")
# plt.grid(True)
# plt.savefig("output/federated_accuracy_curve.png")
# plt.show()