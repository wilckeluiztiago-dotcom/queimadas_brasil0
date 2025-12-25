import pandas as pd
import numpy as np
from pathlib import Path

# Configuração
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / 'dados'
ARQUIVO_SAIDA = DATA_DIR / 'focos_queimadas.csv'

# Estados e suas características aproximadas de queimadas (baseado em histórico INPE)
# Pesos relativos para amostragem (Região Norte e Centro-Oeste com mais focos)
ESTADOS_PESOS = {
    'AC': 0.05, 'AL': 0.005, 'AP': 0.01, 'AM': 0.15, 'BA': 0.08, 'CE': 0.02, 
    'DF': 0.005, 'ES': 0.005, 'GO': 0.06, 'MA': 0.08, 'MT': 0.20, 'MS': 0.08, 
    'MG': 0.05, 'PA': 0.25, 'PB': 0.005, 'PR': 0.02, 'PE': 0.005, 'PI': 0.03, 
    'RJ': 0.005, 'RN': 0.005, 'RS': 0.01, 'RO': 0.10, 'RR': 0.02, 'SC': 0.005, 
    'SP': 0.03, 'SE': 0.005, 'TO': 0.08
}
# Normalizar pesos
total_peso = sum(ESTADOS_PESOS.values())
probs = [p/total_peso for p in ESTADOS_PESOS.values()]
estados = list(ESTADOS_PESOS.keys())

def gerar_dados(ano_inicio=2015, ano_fim=2024, total_focos_ano_base=200000):
    dados = []
    
    np.random.seed(42)
    
    for ano in range(ano_inicio, ano_fim + 1):
        # Variação anual (anos de El Niño com mais fogo)
        fator_climatico = 1.0 + np.random.normal(0, 0.2)
        total_focos = int(total_focos_ano_base * fator_climatico)
        
        # Distribuir focos pelos estados
        focos_estados = np.random.multinomial(total_focos, probs)
        
        for uf, focos in zip(estados, focos_estados):
            # Adicionar área (km2) aproximada para cálculo de offset (não exato, mas útil)
            # Valores ilustrativos
            area = 100000 # Default
            if uf in ['AM', 'PA', 'MT']: area = 1000000
            elif uf in ['SE', 'AL']: area = 20000
            
            dados.append({
                'ano': ano,
                'estado': uf,
                'focos': int(focos),
                'area_km2': area,
                'populacao': np.random.randint(500000, 10000000) # Dummy
            })
            
    df = pd.DataFrame(dados)
    return df

if __name__ == '__main__':
    print("Gerando dados de queimadas...")
    df = gerar_dados()
    df.to_csv(ARQUIVO_SAIDA, index=False)
    print(f"Dados salvos em {ARQUIVO_SAIDA}")
    print(df.head())
