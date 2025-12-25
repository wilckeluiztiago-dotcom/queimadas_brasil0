import numpy as np
from scipy.stats import norm, gamma, poisson
from .matematica import log_fatorial

class Normal:
    @staticmethod
    def logpdf(x, mu, sigma):
        """Log-likelikehood da Normal."""
        # Se sigma é precisão (tau), converter. Aqui assumimos sigma=std dev.
        return np.sum(norm.logpdf(x, loc=mu, scale=sigma))

class PoissonDist:
    @staticmethod
    def logpdf(k, mu):
        """
        Log-likelihood Poisson: k * log(mu) - mu - log(k!)
        k: observações (contagens)
        mu: taxa esperada (lambda)
        """
        # Evitar log(0)
        mu = np.maximum(mu, 1e-10) 
        
        # Termos constantes (log(k!)) podem ser omitidos na otimização/MCMC
        # mas incluímos para completude se necessário, ou usamos scipy.
        # SciPy usa logpmf para discretas
        return np.sum(poisson.logpmf(k, mu))

class GammaDist:
    @staticmethod
    def logpdf(x, alpha, beta):
        """Log-likelihood Gamma parametrizada por shape(alpha) e rate(beta)."""
        return np.sum(gamma.logpdf(x, a=alpha, scale=1/beta))

class ICAR:
    @staticmethod
    def logpdf(phi, W, tau):
        """
        Log-pdf para modelo ICAR (Intrinsic Conditional Autoregressive).
        p(phi | tau) propto tau^(n/2) * exp(-tau/2 * phi' * (D - W) * phi)
        Apenas kernel, ignorando constantes de normalização complexas (det(Q*)).
        """
        # Matriz de precisão Q = D - W
        # D é diagonal com numero de vizinhos
        D = np.diag(np.sum(W, axis=1))
        Q = D - W
        
        quadratic = np.dot(phi.T, np.dot(Q, phi))
        rank = W.shape[0] - 1 # Perda de 1 grau de liberdade no ICAR
        
        log_prob = 0.5 * rank * np.log(tau) - 0.5 * tau * quadratic
        return log_prob
