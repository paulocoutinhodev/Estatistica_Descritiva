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

media_radius_mean=df["radius_mean"].mean()
media_texture_mean=df["texture_mean"].mean()
media_area_mean=df["area_mean"].mean()
print(f'Média do radius_mean: {media_radius_mean.round(2)}')
print(f"Média do texture_mean:{media_texture_mean.round(2)}")
print(f"Média do area_mean:{media_area_mean.round(2)}")

Q1 = df["radius_mean"].quantile(0.25)
Q2 = df["radius_mean"].quantile(0.50)  # mediana
Q3 = df["radius_mean"].quantile(0.75)

IQR = Q3 - Q1

print("Q1 =", Q1)
print("Q2 (mediana) =", Q2)
print("Q3 =", Q3)
print("IQR =", IQR)
