import pandas as pd
import geopandas as gpd
from ..infra.config import ARQUIVO_DADOS_QUEIMADAS, ARQUIVO_MALHA_BRASIL
from ..infra.logger import logger

def carregar_dados_queimadas():
    """Carrega os dados de focos de queimadas."""
    logger.info(f"Carregando dados de: {ARQUIVO_DADOS_QUEIMADAS}")
    try:
        df = pd.read_csv(ARQUIVO_DADOS_QUEIMADAS)
        return df
    except Exception as e:
        logger.error(f"Erro ao carregar CSV: {e}")
        raise

def carregar_mapa_brasil():
    """Carrega o GeoJSON dos estados do Brasil."""
    logger.info(f"Carregando mapa de: {ARQUIVO_MALHA_BRASIL}")
    try:
        gdf = gpd.read_file(ARQUIVO_MALHA_BRASIL)
        # Padronizar nomes de colunas se necessário
        # O GeoJSON do click_that_hood tem 'sigla' como 'sigla'?
        # Vamos verificar depois, mas assum iremos renomear para 'estado'
        if 'sigla' in gdf.columns:
            gdf = gdf.rename(columns={'sigla': 'estado'})
        elif 'name' in gdf.columns:
             # Mapeamento simples nome -> sigla (simplificação)
             # Na verdade, precisamos ver o que tem no arquivo.
             pass
        return gdf
    except Exception as e:
        logger.error(f"Erro ao carregar GeoJSON: {e}")
        raise
