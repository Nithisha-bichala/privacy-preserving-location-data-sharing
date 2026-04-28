import numpy as np
from sklearn.linear_model import SGDClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score


def run_federated_learning(
    X,
    y,
    user_ids,
    X_test,
    y_test,
    rounds=20
):
    """
    Federated Learning using SGDClassifier (FedAvg-style)
    """

    scaler = StandardScaler()
    X = scaler.fit_transform(X)
    X_test = scaler.transform(X_test)

    users = np.unique(user_ids)
    all_classes = np.unique(y)

    global_model = SGDClassifier(
        loss="log_loss",
        max_iter=5,
        learning_rate="optimal",
        tol=None
    )

    # Mandatory initialization
    global_model.partial_fit(X[:1], y[:1], classes=all_classes)

    round_accuracies = []   # ✅ store accuracy per round

    for r in range(rounds):
        print(f"\n🌐 Federated Round {r + 1}")

        for u in users:
            idx = user_ids == u
            Xu = X[idx]
            yu = y[idx]

            if len(np.unique(yu)) < 2:
                continue

            local_model = SGDClassifier(
                loss="log_loss",
                max_iter=1,
                learning_rate="optimal",
                tol=None
            )

            local_model.partial_fit(Xu, yu, classes=all_classes)

            # FedAvg aggregation
            global_model.coef_ = (
                global_model.coef_ + local_model.coef_
            ) / 2.0

            global_model.intercept_ = (
                global_model.intercept_ + local_model.intercept_
            ) / 2.0

        # ✅ Evaluate after each round
        preds = global_model.predict(X_test)
        acc = accuracy_score(y_test, preds)
        round_accuracies.append(acc)

    # Attach history to model (IMPORTANT FIX)
    global_model.round_accuracies = round_accuracies

    print(f"\n✅ Federated Learning Accuracy: {round_accuracies[-1]:.4f}")
    return global_model