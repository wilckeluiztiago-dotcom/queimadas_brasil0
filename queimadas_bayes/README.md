# Modelagem Bayesiana Hierárquica de Queimadas no Brasil

**Autor:** Luiz Tiago Wilcke  
**Data:** Dezembro de 2025

## Visão Geral

Este projeto implementa uma análise estatística espacial avançada dos focos de queimadas e incêndios florestais no Brasil. Utilizando uma abordagem **Bayesiana Hierárquica**, especificamente o modelo **Besag-York-Mollié (BYM)**, o sistema é capaz de:

1.  Estimar o risco relativo de queimadas em cada estado (UF).
2.  Separar a variabilidade espacial estruturada (efeitos de vizinhança) do ruído aleatório.
3.  Gerar mapas de risco suavizados, corrigindo distorções em áreas com pouca população/área.

## Metodologia

O modelo foi construído "do zero" em Python, sem dependência de bibliotecas de alto nível como PyMC ou Stan, demonstrando o domínio dos algoritmos fundamentais.

### Modelo Estatístico (BYM)

Seja $Y_i$ o número de focos de queimadas na região $i$, e $E_i$ o número esperado de focos (baseado numa taxa global). Assumimos:

$$ Y_i \sim \text{Poisson}(\mu_i) $$
$$ \mu_i = E_i \exp(\theta_i) $$
$$ \theta_i = \alpha + u_i + v_i $$

Onde:
*   $\alpha$: Intercepto global (risco base).
*   $u_i$: Componente espacial estruturado, seguindo um modelo **ICAR (Intrinsic Conditional Autoregressive)**:
    $$ u_i | u_{-i}, \tau_u \sim N\left( \frac{\sum_{j \in \delta_i} u_j}{n_i}, \frac{1}{n_i \tau_u} \right) $$
    Onde $\delta_i$ são os vizinhos de $i$ e $n_i$ é o número de vizinhos.
*   $v_i$: Componente de efeito aleatório não estruturado:
    $$ v_i \sim N(0, \tau_v^{-1}) $$
*   $\tau_u, \tau_v$: Precisões (inverso da variância) com prior Gamma:
    $$ \tau \sim \text{Gamma}(1.0, 0.01) $$

### Algoritmo de Inferência (Pseudocódigo)

Utilizamos **Markov Chain Monte Carlo (MCMC)** com o algoritmo **Metropolis-within-Gibbs**.

```text
Inicializar parâmetros:
    alpha = 0
    u = [0, 0, ..., 0]
    v = [0, 0, ..., 0]
    tau_u = 1, tau_v = 1

Para cada iteração t de 1 a N:
    
    1. Atualizar Alpha (Metropolis):
       alpha_prop = alpha + Normal(0, scale)
       ratio = posterior(alpha_prop) / posterior(alpha)
       Se Uniform(0,1) < ratio: alpha = alpha_prop
       
    2. Atualizar Precisões (Metropolis no log-space):
       tau_prop = tau * exp(Normal(0, scale))
       ratio = posterior(tau_prop) / posterior(tau) * jacobiano
       Se Uniform(0,1) < ratio: tau = tau_prop
       
    3. Atualizar Campos Latentes (Component-wise Metropolis):
       Para cada região i:
           # Atualizar Espacial (u)
           u_prop = u_i + Normal(0, scale)
           u_vec_prop = u com u_i alterado
           ratio = posterior_u(u_vec_prop) / posterior_u(u)
           Se aceitar: u[i] = u_prop
           
           # Atualizar Ruído (v)
           Similar para v_i
```

*   **Total de Iterações:** 10.000
*   **Burn-in:** 2.000
*   **Thinning:** 5

## Estrutura do Projeto

O código é modular e segue boas práticas de engenharia de software:

*   `queimadas_bayes/`
    *   `dados/`: Carregamento e tratamento geoespacial.
    *   `estatistica/`: Implementação pura de densidades de probabilidade (Log-PDFs).
    *   `modelo/`: Definição do grafo probabilístico BYM.
    *   `mcmc/`: Amostrador Metropolis-Hastings customizado.
    *   `diagnostico/`: Cálculo de médias posteriores e intervalos de credibilidade.
    *   `relatorio/`: Geração de PDFs e Mapas.

## Como Executar

1.  Instale as dependências:
    ```bash
    pip install numpy pandas scipy geopandas libpysal matplotlib seaborn reportlab tqdm
    ```
2.  Execute o módulo principal:
    ```bash
    python queimadas_bayes/main.py
    ```

## Resultados

O sistema gera automaticamente na pasta `saida/`:
*   `Relatorio_Queimadas_Bayes.pdf`: Documento completo com análise.
*   `mapa_rr.png`: Mapa do Brasil com o risco relativo estimado.
*   `trace_alpha.png`: Gráfico de convergência da cadeia MCMC.

---
Desenvolvido por **Luiz Tiago Wilcke**.
