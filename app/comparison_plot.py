import matplotlib.pyplot as plt
import os

# Default values
central_acc = 0.72
ldp_acc = 0.65

# Read federated accuracy
fed_path = os.path.join(os.path.dirname(__file__), "..", "output", "fed_result.txt")

if os.path.exists(fed_path):
    with open(fed_path, "r") as f:
        fed_acc = float(f.read())
else:
    fed_acc = 0.75  # fallback

labels = ["Central", "Central + Noise", "Federated"]
values = [central_acc, ldp_acc, fed_acc]

plt.figure()
plt.bar(labels, values)
plt.ylabel("Accuracy")
plt.title("Model Comparison")

plt.ylim(0, 1)
plt.grid(axis="y")

plt.savefig("output/model_comparison.png")
plt.show()
# import matplotlib.pyplot as plt

# def plot_privacy_utility():
#     """
#     Plot Privacy vs Utility tradeoff for different noise levels
#     """

#     labels = ["Low Noise", "Medium Noise", "High Noise"]

#     # Demo values (you can adjust)
#     privacy = [40, 65, 85]
#     utility = [90, 75, 60]

#     x = range(len(labels))

#     plt.figure()

#     plt.bar(x, privacy, width=0.4, label="Privacy", align="center")
#     plt.bar(x, utility, width=0.4, label="Utility", align="edge")

#     plt.xticks(x, labels)
#     plt.ylabel("Score (%)")
#     plt.title("Privacy vs Utility Tradeoff")

#     plt.legend()
#     plt.grid(axis="y")

#     plt.savefig("output/privacy_vs_utility.png")
#     plt.show()


# # Run directly
# if __name__ == "__main__":
#     plot_privacy_utility()
# import matplotlib.pyplot as plt

# central_acc = 0.72
# ldp_acc = 0.65
# fed_acc = 0.78

# labels = ["Central", "Central + LDP", "Federated"]
# values = [central_acc, ldp_acc, fed_acc]

# plt.figure()
# plt.bar(labels, values)
# plt.ylabel("Accuracy")
# plt.title("Model Accuracy Comparison")
# plt.ylim(0, 1)
# plt.grid(axis="y")
# plt.savefig("output/model_comparison.png")
# plt.show()