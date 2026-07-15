import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# -----------------------------
# Read Dataset
# -----------------------------

df = pd.read_csv("wine.csv")

print(df.head())

# -----------------------------
# Features
# -----------------------------

X = df.drop("Wine", axis=1)

# -----------------------------
# Standardize
# -----------------------------

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

# -----------------------------
# PCA
# -----------------------------

pca = PCA(n_components=5)

principal_components = pca.fit_transform(X_scaled)

# -----------------------------
# PCA DataFrame
# -----------------------------

pca_df = pd.DataFrame(
    principal_components,
    columns=["PC1","PC2","PC3","PC4","PC5"]
)

print(pca_df.head())

# -----------------------------
# Explained Variance
# -----------------------------

print("\nExplained Variance Ratio")

print(pca.explained_variance_ratio_)

print("\nTotal Variance")

print(sum(pca.explained_variance_ratio_))

# -----------------------------
# Factor Loadings
# -----------------------------

factor_loadings = pd.DataFrame(
    pca.components_.T,
    columns=["PC1","PC2","PC3","PC4","PC5"],
    index=X.columns
)

print("\nFactor Loadings")

print(factor_loadings)

# -----------------------------
# Scree Plot
# -----------------------------

plt.figure(figsize=(8,5))

plt.plot(
    range(1,6),
    pca.explained_variance_ratio_,
    marker='o'
)

plt.title("Scree Plot")

plt.xlabel("Principal Component")

plt.ylabel("Explained Variance")

plt.grid()

plt.savefig("scree_plot.png")

# -----------------------------
# Scatter Plot
# -----------------------------

plt.figure(figsize=(8,6))

plt.scatter(
    pca_df["PC1"],
    pca_df["PC2"],
    c=df["Wine"]
)

plt.xlabel("PC1")

plt.ylabel("PC2")

plt.title("PCA Scatter Plot")

plt.savefig("scatter_plot.png")

# -----------------------------
# Heatmap
# -----------------------------

plt.figure(figsize=(12,8))

sns.heatmap(
    factor_loadings,
    annot=True,
    cmap="coolwarm"
)

plt.title("Factor Loadings")

plt.savefig("heatmap.png")

plt.show()