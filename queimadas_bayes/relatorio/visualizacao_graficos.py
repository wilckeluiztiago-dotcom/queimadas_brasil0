import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

def plotar_trace(amostras, output_dir):
    """Gera traceplots para parâmetros principais."""
    output_dir = Path(output_dir)
    alphas = [a['alpha'] for a in amostras]
    
    plt.figure(figsize=(10, 4))
    plt.plot(alphas)
    plt.title('Traceplot - Alpha (Intercepto)')
    plt.xlabel('Iteração')
    plt.ylabel('Valor')
    plt.savefig(output_dir / 'trace_alpha.png')
    plt.close()
    
    # Densidade Alpha
    plt.figure(figsize=(10, 4))
    sns.histplot(alphas, kde=True)
    plt.title('Densidade Posterior - Alpha')
    plt.savefig(output_dir / 'densidade_alpha.png')
    plt.close()

def plotar_mapa_risco(gdf, rr_medio, output_dir):
    """Plota mapa de Risco Relativo."""
    output_dir = Path(output_dir)
    
    # Adicionar RR ao GeoDataFrame
    gdf['RR'] = rr_medio
    
    plt.figure(figsize=(12, 10))
    gdf.plot(column='RR', cmap='OrRd', legend=True, 
             legend_kwds={'label': "Risco Relativo Estimado", 'orientation': "horizontal"})
    plt.title('Risco Relativo de Queimadas (Modelo Bayesiano)')
    plt.axis('off')
    plt.savefig(output_dir / 'mapa_rr.png', dpi=300, bbox_inches='tight')
    plt.close()
