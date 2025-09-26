
import pandas as pd

url = "https://archive.ics.uci.edu/ml/machine-learning-databases/breast-cancer-wisconsin/wdbc.data"

#nomes das colunas

df = pd.read_csv(url, header=None)

colunas = [
    "id", "diagnostico",
    "radius_mean", "texture_mean", "perimeter_mean", "area_mean", "smoothness_mean",
    "compactness_mean", "concavity_mean", "concave_points_mean", "symmetry_mean", "fractal_dimension_mean",
    "radius_se", "texture_se", "perimeter_se", "area_se", "smoothness_se",
    "compactness_se", "concavity_se", "concave_points_se", "symmetry_se", "fractal_dimension_se",
    "radius_worst", "texture_worst", "perimeter_worst", "area_worst", "smoothness_worst",
    "compactness_worst", "concavity_worst", "concave_points_worst", "symmetry_worst", "fractal_dimension_worst"
]

df.columns = colunas

df_num = df.copy()
df_num["diagnostico"] = df_num["diagnostico"].map({"M": 1, "B": 0})
corrs = df_num.corr()["diagnostico"].drop("diagnostico").abs().sort_values(ascending=False)
print("Top 3 variáveis mais correlacionadas com diagnóstico:")
print(corrs.head(3))

