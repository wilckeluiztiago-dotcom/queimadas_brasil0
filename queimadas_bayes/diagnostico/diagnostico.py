import numpy as np
import pandas as pd

def calcular_estatisticas(amostras):
    """
    Calcula média, desvio padrão e intervalos de credibilidade (HPD/Quantiles).
    """
    df_amostras = pd.DataFrame(amostras)
    
    resumo = {}
    
    # Parâmetros escalares
    for col in ['alpha', 'tau_u', 'tau_v']:
         dados = df_amostras[col]
         resumo[col] = {
             'mean': np.mean(dados),
             'sd': np.std(dados),
             'q025': np.quantile(dados, 0.025),
             'q975': np.quantile(dados, 0.975)
         }
         
    # Parâmetros vetoriais (u, v) -> separar por índice
    # df_amostras['u'] é uma coluna de arrays. Precisamos explodir.
    u_matrix = np.vstack(df_amostras['u'].values) # Shape (N_samples, 27)
    v_matrix = np.vstack(df_amostras['v'].values)
    
    risco_relativo_total = np.exp(resumo['alpha']['mean'] + u_matrix + v_matrix) # RR médio posterior aproximado
    rr_medio = np.mean(risco_relativo_total, axis=0)
    
    return resumo, rr_medio

def gelman_rubin(cadeias):
    """Placeholder para R-hat se rodarmos multiplas cadeias."""
    pass
