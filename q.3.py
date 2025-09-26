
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




print(f"A média radius_mean separada por {df.groupby("diagnostico")["radius_mean"].mean().round(2)}")

md_area_worst=df.groupby("diagnostico")["area_worst"].mean().round(2)

if md_area_worst["M"]>md_area_worst["B"]:
    print(f"A maior média radius_mean é do diagnostico do tipo Maligno. A sua média é {md_area_worst["M"]}, enquanto a média do diagnostico Benigno é {md_area_worst["B"]} ")
else:
    print(f"A maior média radius_mean é do diagnostico do tipo Benigno.A sua média é {md_area_worst["B"]}, enquanto a média do diagnostico Maligno é {md_area_worst["M"]}")

