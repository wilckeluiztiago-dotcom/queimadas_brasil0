class Priors:
    """Definição dos hiperparâmetros do modelo."""
    
    # Prior para o Intercepto (alpha) ~ Normal(0, 100)
    ALPHA_MU = 0.0
    ALPHA_SIGMA = 100.0 # Baixa precisão (vaga)
    
    # Prior para coeficientes de regressão (beta) ~ Normal(0, 100)
    BETA_MU = 0.0
    BETA_SIGMA = 100.0
    
    # Prior para precisão espacial (tau_u) ~ Gamma(1, 0.01) [Uninformative]
    TAU_U_ALPHA = 1.0
    TAU_U_BETA = 0.01 # Rate
    
    # Prior para precisão do ruído (tau_v) ~ Gamma(1, 0.01)
    TAU_V_ALPHA = 1.0
    TAU_V_BETA = 0.01
