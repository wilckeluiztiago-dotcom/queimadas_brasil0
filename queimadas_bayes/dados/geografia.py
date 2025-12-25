import geopandas as gpd
import pandas as pd
import numpy as np
from libpysal.weights import Queen
from .loader import carregar_mapa_brasil, carregar_dados_queimadas
from ..infra.logger import logger

def preparar_dados_espaciais(ano_analise=2023):
    """
    Combina dados de queimadas com a malha geográfica.
    Filtra por ano e calcula a matriz de adjacência.
    """
    logger.info(f"Preparando dados espaciais para o ano {ano_analise}")
    
    # Carregar
    df_queimadas = carregar_dados_queimadas()
    gdf_brasil = carregar_mapa_brasil()
    
    # Filtrar ano
    df_ano = df_queimadas[df_queimadas['ano'] == ano_analise].copy()
    
    # Tratamento preliminar do GeoJSON para garantir 'sigla'
    # O geojson baixado tem 'sigla' na property? 
    # Olhando o chunk: tem apenas geometry e type. As props estão no final que não vi.
    # Mas o click_that_hood normalmente tem 'sigla'.
    
    # Merge
    # Assumindo que o GeoJSON tem uma coluna de ligação compatível (ex: 'sigla' ou 'name')
    # Vou inspecionar o gdf primeiro se fosse interativo, mas aqui vou tentar merge pelo 'sigla' ou criar.
    # O GeoJSON click_that_hood tem 'name' e 'sigla' normalmente.
    
    # Identificar coluna de estado no GeoJSON
    # O loader já padroniza para 'estado' se encontrar 'sigla'
    coluna_estado_geo = None
    if 'estado' in gdf_brasil.columns:
        coluna_estado_geo = 'estado'
    elif 'sigla' in gdf_brasil.columns:
         coluna_estado_geo = 'sigla'
    elif 'acronym' in gdf_brasil.columns:
        coluna_estado_geo = 'acronym'
    
    if coluna_estado_geo:
        logger.info(f"Usando coluna '{coluna_estado_geo}' para merge.")
        # Se as duas colunas têm o mesmo nome ('estado'), o merge deve especificar 'on' ou sufixos
        if coluna_estado_geo == 'estado':
             gdf_final = gdf_brasil.merge(df_ano, on='estado', how='inner')
        else:
             gdf_final = gdf_brasil.merge(df_ano, left_on=coluna_estado_geo, right_on='estado', how='inner')
    else:
        logger.warning("Coluna de sigla não encontrada. Usando 'name' e convertendo.")
        # Mapeamento reverso simplificado ou tentativa de merge direto se nomes baterem
        # Vamos tentar um merge direto pelo nome se 'estado' no CSV fosse nome completo (mas é sigla)
        # Como o CSV tem sigla, e o GeoJSON pode ter 'name' (Acre), precisamos de um depara.
        # Mas verificando o output do check_geo.py, vimos que tem 'sigla' sim!
        # "Colunas do GeoJSON: Index(['id', 'name', 'sigla', ...])"
        # O problema deve ser o conteudo da sigla ou types.
        
        # Vamos forçar verificação
        logger.error("Falha na logica de detecção de colunas. Abortando.")
        raise ValueError("GeoJSON sem coluna de sigla identificável.")

    if gdf_final.empty:
        logger.error("Merge resultou em DataFrame vazio! Verifique correspondência de siglas.")
        raise ValueError("Merge vazio. Siglas não batem (ex: 'SP' vs 'Sao Paulo').")

    if 'focos' not in gdf_final.columns:
        logger.error("Coluna 'focos' ausente após merge.")
        raise KeyError("Coluna 'focos' não encontrada.")

    # Calcular Matriz de Pesos (W)
    logger.info("Calculando pesos espaciais (Rainha/Queen)...")
    try:
        # Ignorar warning de use_index
        w = Queen.from_dataframe(gdf_final, use_index=False)
        w.transform = 'r' # Row-startdardized
    except Exception as e:
        logger.error(f"Erro ao calcular matriz W: {e}")
        w = None

    return gdf_final, w

def obter_matriz_adjacencia(w):
    """Converte objeto W do libpysal para matriz densa numpy."""
    if w is None:
        return np.eye(27) # Fallback identity
    return w.full()[0]
