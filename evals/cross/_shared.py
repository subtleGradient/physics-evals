"""Code shared by the evals of the cross pack: combining measurements that disagree."""
import math


def weighted_mean(values, sigmas):
    """(mean, its standard error, chi-squared) of values weighted by 1 / sigma^2."""
    weights = [1.0 / s ** 2 for s in sigmas]
    mean = sum(w * v for w, v in zip(weights, values)) / sum(weights)
    chi2 = sum(w * (v - mean) ** 2 for w, v in zip(weights, values))
    return mean, math.sqrt(1.0 / sum(weights)), chi2


def random_effects(values, sigmas):
    """DerSimonian and Laird's moment estimate.  Each measurement is truth + b_i + e_i, with e_i its stated error
    and b_i an unrecognized error of variance tau^2, the same in size for every measurement of the kind.
    tau^2 = max(0, (Q - (n - 1)) / (S1 - S2 / S1)) with Q the chi-squared about the weighted mean and S1, S2 the
    sums of the weights and of their squares.  Returns the mean weighted by 1 / (sigma_i^2 + tau^2), its standard
    error, and tau."""
    n = len(values)
    _, _, q = weighted_mean(values, sigmas)
    weights = [1.0 / s ** 2 for s in sigmas]
    c = sum(weights) - sum(w * w for w in weights) / sum(weights)
    tau2 = max(0.0, (q - (n - 1)) / c)
    star = [1.0 / (s ** 2 + tau2) for s in sigmas]
    mean_star = sum(w * v for w, v in zip(star, values)) / sum(star)
    return mean_star, math.sqrt(1.0 / sum(star)), math.sqrt(tau2)
