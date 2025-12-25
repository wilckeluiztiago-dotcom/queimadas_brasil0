import os
from pathlib import Path

# Diretórios
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / 'dados'
OUTPUT_DIR = BASE_DIR / 'saida'
LOG_DIR = BASE_DIR / 'logs'

# Criar diretórios se não existirem
OUTPUT_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)

# Parâmetros MCMC
MCMC_ITERACOES = 10000
MCMC_BURN_IN = 2000
MCMC_THINNING = 5
SEED = 42

# Parâmetros do Modelo
PRIOR_PRECISION_SHAPE = 1.0
PRIOR_PRECISION_RATE = 0.01

# Configurações de Dados
ESTADOS_BRASIL = [
    'AC', 'AL', 'AP', 'AM', 'BA', 'CE', 'DF', 'ES', 'GO', 'MA', 'MT', 'MS', 'MG', 
    'PA', 'PB', 'PR', 'PE', 'PI', 'RJ', 'RN', 'RS', 'RO', 'RR', 'SC', 'SP', 'SE', 'TO'
]

# Variáveis do Arquivo de Configuração
ARQUIVO_DADOS_QUEIMADAS = DATA_DIR / 'focos_queimadas.csv'
ARQUIVO_MALHA_BRASIL = DATA_DIR / 'br_estados.json'
