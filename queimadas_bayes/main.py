import sys
from pathlib import Path
import numpy as np

# Adicionar diretorio raiz ao path para imports funcionarem se rodar direto
sys.path.append(str(Path(__file__).resolve().parent.parent))

from queimadas_bayes.infra.config import OUTPUT_DIR, ESTADOS_BRASIL
from queimadas_bayes.infra.logger import logger
from queimadas_bayes.dados.geografia import preparar_dados_espaciais
from queimadas_bayes.modelo.bym import ModeloBYM
from queimadas_bayes.mcmc.amostrador import AmostradorMCMC
from queimadas_bayes.diagnostico.diagnostico import calcular_estatisticas
from queimadas_bayes.relatorio.visualizacao_graficos import plotar_trace, plotar_mapa_risco
from queimadas_bayes.relatorio.pdf_generator import gerar_pdf_relatorio

def main():
    logger.info("=== Iniciando Análise Bayesiana de Queimadas ===")
    
    # 1. Preparar Dados
    try:
        gdf, w = preparar_dados_espaciais(ano_analise=2023)
        if w is None:
            logger.error("Falha fatal na matriz de pesos.")
            return
    except Exception as e:
        logger.error(f"Erro na preparação de dados: {e}")
        return

    # Dados observados e esperados
    y = gdf['focos'].values
    
    # Cálculo simples de esperado (E) baseado na população/area apenas como exemplo
    # Taxa global r = sum(y) / sum(pop)
    # E_i = pop_i * r
    populacao = gdf['populacao'].values
    taxa_global = np.sum(y) / np.sum(populacao)
    E = populacao * taxa_global
    
    logger.info(f"Dados carregados. {len(y)} regiões.")
    
    # 2. Instanciar Modelo
    modelo = ModeloBYM(y, E, w)
    
    # 3. Amostragem MCMC
    amostrador = AmostradorMCMC(modelo)
    # Reduzindo iterações para teste rápido se necessário, mas mantendo config padrão
    amostras = amostrador.executar()
    
    # 4. Diagnóstico e Estatísticas
    logger.info("Calculando estatísticas posteriores...")
    stats, rr_medio = calcular_estatisticas(amostras)
    
    # 5. Visualização
    logger.info("Gerando gráficos e mapas...")
    plotar_trace(amostras, OUTPUT_DIR)
    plotar_mapa_risco(gdf, rr_medio, OUTPUT_DIR)
    
    # 6. Relatório
    logger.info("Gerando PDF final...")
    pdf_path = OUTPUT_DIR / 'Relatorio_Queimadas_Bayes.pdf'
    gerar_pdf_relatorio(pdf_path, stats, OUTPUT_DIR)
    
    logger.info(f"Processo concluído com sucesso. Relatório em: {pdf_path}")

if __name__ == '__main__':
    main()
