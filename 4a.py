import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import ListedColormap
from sklearn.datasets import load_digits  # Loaded a different dataset
from sklearn.decomposition import PCA  # Component decomposition for 2D visualization
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

# 1. Load the Digits dataset
digits = load_digits()
X_raw = digits.data  # 64 features per image (8x8 pixels)
y = digits.target
target_names = [str(i) for i in range(10)]

# Dimensionality Reduction: Compress 64 features to 2 components for 2D charting
pca = PCA(n_components=2)
X = pca.fit_transform(X_raw)

# ================= PRINT TOP 5 DATA ROWS =================
print("==================================================")
print("             TOP 5 DATASET ROWS (PCA Coords)      ")
print("==================================================")
df_preview = pd.DataFrame(X, columns=["Component 1", "Component 2"])
df_preview["Digit ID"] = y
print(df_preview.head(5))
print("==================================================\n")
# ================================================================

# 2. Split dataset into training (60%) and testing (40%) sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.4, random_state=1
)

# 3. Initialize and train the KNN Classifier
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train, y_train)

# 4. Make predictions
y_pred = knn.predict(X_test)

# 5. Define colormaps for background boundary and scatter points (10 distinct classes)
colors = [
    "#FF0000",
    "#00FF00",
    "#0000FF",
    "#FFFF00",
    "#FF00FF",
    "#00FFFF",
    "#FFA500",
    "#800080",
    "#A52A2A",
    "#008080",
]
cmap_light = ListedColormap(
    [
        "#FFCCCC",
        "#CCFFCC",
        "#CCCCFF",
        "#FFFFCC",
        "#FFCCFF",
        "#CCFFFF",
        "#FFE5CC",
        "#E5CCFF",
        "#F5DCFF",
        "#CCE6E6",
    ]
)

# Plotting the Decision Boundary Background
x_min, x_max = X[:, 0].min() - 2, X[:, 0].max() + 2
y_min, y_max = X[:, 1].min() - 2, X[:, 1].max() + 2
xx, yy = np.meshgrid(np.arange(x_min, x_max, 0.2), np.arange(y_min, y_max, 0.2))
Z = knn.predict(np.c_[xx.ravel(), yy.ravel()])
Z = Z.reshape(xx.shape)

plt.figure(figsize=(12, 8))
plt.pcolormesh(xx, yy, Z, cmap=cmap_light, alpha=0.5)

# 6. Separate and plot correct vs wrong predictions
for idx, class_name in enumerate(target_names):
    class_mask = y_test == idx

    # Correct predictions
    correct_mask = class_mask & (y_test == y_pred)
    plt.scatter(
        X_test[correct_mask, 0],
        X_test[correct_mask, 1],
        c=colors[idx],
        marker="o",
        edgecolor="k",
        s=40,
        label=f"Correct '{class_name}'",
    )

    # Wrong predictions
    wrong_mask = class_mask & (y_test != y_pred)
    if np.any(wrong_mask):
        plt.scatter(
            X_test[wrong_mask, 0],
            X_test[wrong_mask, 1],
            c="black",  # Used solid black for visibility across 10 colors
            marker="X",
            s=120,
            linewidths=1,
            edgecolor="white",
            label=f"Wrong '{class_name}'",
        )

# Graph Details
plt.title(
    "KNN Classification on Handwritten Digits (Compressed 2D PCA Space)",
    fontsize=14,
    fontweight="bold",
)
plt.xlabel("Principal Component 1", fontsize=12)
plt.ylabel("Principal Component 2", fontsize=12)
plt.legend(loc="upper right", bbox_to_anchor=(1.2, 1))
plt.grid(True, linestyle="--", alpha=0.5)

# Render Graph
plt.tight_layout()
plt.show()
