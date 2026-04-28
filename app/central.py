
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score


def run_central_training(X_train, y_train, X_test, y_test):
    """
    Centralized training using Logistic Regression
    """

    # Scale data
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # Train model
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train_scaled, y_train)

    # Predict
    preds = model.predict(X_test_scaled)
    acc = accuracy_score(y_test, preds)

    print(f"Centralized Training Accuracy: {acc:.4f}")

    return model, acc

# import numpy as np
# from sklearn.linear_model import LogisticRegression
# from sklearn.preprocessing import StandardScaler

# def train_privacy_model(X, y):
#     """
#     Train a simple model to classify privacy risk.
#     """

#     scaler = StandardScaler()
#     X_scaled = scaler.fit_transform(X)

#     model = LogisticRegression(max_iter=500)
#     model.fit(X_scaled, y)

#     return model, scaler


# def predict_risk(model, scaler, X):
#     """
#     Predict privacy risk level.
#     """
#     X_scaled = scaler.transform(X)
#     return model.predict(X_scaled)
# import numpy as np
# from sklearn.linear_model import LogisticRegression
# from sklearn.preprocessing import StandardScaler
# from sklearn.metrics import accuracy_score

# def run_central_training(X_train, y_train, X_test, y_test):
#     """
#     Standard centralized training using Logistic Regression.

#     Parameters:
#         X_train, y_train: Training features and labels
#         X_test, y_test: Test features and labels

#     Returns:
#         model: Trained LogisticRegression model
#         acc: Test accuracy
#     """

#     # Scale the features
#     scaler = StandardScaler()
#     X_train_scaled = scaler.fit_transform(X_train)
#     X_test_scaled = scaler.transform(X_test)

#     # Initialize and train model
#     model = LogisticRegression(max_iter=1000, solver="lbfgs")
#     model.fit(X_train_scaled, y_train)

#     # Predict and evaluate
#     preds = model.predict(X_test_scaled)
#     acc = accuracy_score(y_test, preds)

#     print(f"Centralized Training Accuracy: {acc:.4f}")
#     return model, acc

# # ✅ Optional: run directly if file is executed
# if __name__ == "__main__":
#     from data_loader import load_data

#     X_train, y_train, u_train, X_test, y_test = load_data()
#     run_central_training(X_train, y_train, X_test, y_test)