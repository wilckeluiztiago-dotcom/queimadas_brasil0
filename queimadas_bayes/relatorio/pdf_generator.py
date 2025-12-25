from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib import colors
from pathlib import Path

def gerar_pdf_relatorio(output_path, stats, img_dir):
    c = canvas.Canvas(str(output_path), pagesize=letter)
    width, height = letter
    img_dir = Path(img_dir)
    
    # Título
    c.setFont("Helvetica-Bold", 18)
    c.drawString(1*inch, height - 1*inch, "Relatório de Análise Bayesiana de Queimadas")
    
    c.setFont("Helvetica", 12)
    c.drawString(1*inch, height - 1.5*inch, "Autor: Luiz Tiago Wilcke")
    c.drawString(1*inch, height - 1.7*inch, "Modelo: Poisson-Lognormal Hierárquico (BYM)")
    
    # Resumo Estatístico
    y = height - 2.5*inch
    c.setFont("Helvetica-Bold", 14)
    c.drawString(1*inch, y, "Estatísticas Posteriores (Resumo)")
    y -= 0.3*inch
    
    c.setFont("Courier", 10)
    texto_stats = [
        f"Alpha (Intercepto): Média={stats['alpha']['mean']:.3f} [{stats['alpha']['q025']:.3f}, {stats['alpha']['q975']:.3f}]",
        f"Tau_u (Espacial):   Média={stats['tau_u']['mean']:.3f}",
        f"Tau_v (Ruído):      Média={stats['tau_v']['mean']:.3f}"
    ]
    
    for linha in texto_stats:
        c.drawString(1*inch, y, linha)
        y -= 0.2*inch
        
    # Imagens
    # Mapa
    y -= 4*inch
    try:
        c.drawImage(str(img_dir / 'mapa_rr.png'), 1*inch, y, width=6*inch, height=3.5*inch, preserveAspectRatio=True)
    except:
        c.drawString(1*inch, y, "Mapa não encontrado.")
    
    c.drawString(1*inch, y - 0.2*inch, "Figura 1: Distribuição espacial do Risco Relativo estimado.")
    
    # Nova Página para Traceplots
    c.showPage()
    
    y = height - 1*inch
    c.setFont("Helvetica-Bold", 14)
    c.drawString(1*inch, y, "Diagnóstico de Convergência")
    y -= 4*inch
    
    try:
        c.drawImage(str(img_dir / 'trace_alpha.png'), 1*inch, y, width=6*inch, height=3*inch, preserveAspectRatio=True)
    except:
         c.drawString(1*inch, y, "Traceplot não encontrado.")
         
    c.drawString(1*inch, y - 0.2*inch, "Figura 2: Traceplot do parâmetro Alpha.")
    
    c.save()
