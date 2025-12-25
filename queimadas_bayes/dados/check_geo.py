import geopandas as gpd
from pathlib import Path

path = Path(__file__).resolve().parent / 'br_estados.json'
gdf = gpd.read_file(path)
print("Colunas do GeoJSON:", gdf.columns)
print("Primeiras linhas:\n", gdf.head(2))
