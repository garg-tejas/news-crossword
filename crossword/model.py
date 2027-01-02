"""Solve model: Bayesian logistic regression P(persona solves word), plus Poisson-binomial."""
import math

from . import config

# name -> (prior mean, prior sd). The v0 guess is deliberately mild: readers do better on their
# own topic and with more direct clues; everything else is unknown (mean 0).
PRIOR = {
    "intercept": (0.0, 1.0),
    "own_topic": (1.0, 1.0),
    "headline_self": (0.0, 1.0),
    "headline_other": (0.0, 0.7),
    "own_x_headline": (0.0, 0.7),
    "clue_overlap": (0.0, 0.7),
    "directness": (0.5, 0.7),
    "off_x_directness": (0.0, 1.0),  # clue level may matter more to readers off their topic
    "guessable": (0.0, 1.0),  # a rater's estimate; v0 ignores it and must learn whether to trust it
    "length": (0.0, 0.5),
    "crossings": (0.0, 0.5),
    "is_sports_fan": (0.0, 0.5),
    "is_entertainment_fan": (0.0, 0.5),
    "is_current_affairs_fan": (0.0, 0.5),
}
NAMES = tuple(PRIOR)


def log_odds(percent):
    """Rating 0-100 on a log-odds scale where 50 is 0, so that 2 against 20 counts as much as 80
    against 98. The two ends are infinite there, so 0 and 100 are read as 1 and 99."""
    p = min(99, max(1, percent)) / 100
    return math.log(p / (1 - p)) / 2


def vector(persona, own_topic, headline_self, headline_other, clue_overlap, directness, length,
           crossings, guessable):
    values = {
        "intercept": 1.0, "own_topic": float(own_topic), "headline_self": float(headline_self),
        "headline_other": float(headline_other), "own_x_headline": float(own_topic and headline_self),
        "clue_overlap": clue_overlap, "directness": directness - 2.0,
        "off_x_directness": 0.0 if own_topic else directness - 2.0,
        "guessable": 0.0 if own_topic else log_odds(guessable),
        "length": (length - 6) / 3,
        "crossings": (crossings - 2) / 2,
        **{f"is_{p}": float(p == persona) for p in config.PERSONAS},
    }
    return [values[n] for n in NAMES]


def sigmoid(z):
    return 1 / (1 + math.exp(-max(-30.0, min(30.0, z))))


def predict(weights, x, cov=None):
    """P(solve). With the posterior covariance, uncertainty pulls the estimate towards 0.5
    (the usual probit-style approximation to the Bayesian predictive probability)."""
    z = sum(w * v for w, v in zip(weights, x))
    if cov:
        variance = sum(a * sum(c * b for c, b in zip(row, x)) for a, row in zip(x, cov) if a)
        z /= math.sqrt(1 + math.pi * variance / 8)
    return sigmoid(z)


def prior_cov():
    return [[sd ** 2 if i == j else 0.0 for j in range(len(PRIOR))]
            for i, (_, sd) in enumerate(PRIOR.values())]


def invert(matrix):
    n = len(matrix)
    a = [list(row) + [float(i == j) for j in range(n)] for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(a[r][col]))
        a[col], a[pivot] = a[pivot], a[col]
        scale = a[col][col]
        a[col] = [v / scale for v in a[col]]
        for r in range(n):
            if r != col and a[r][col]:
                factor = a[r][col]
                a[r] = [v - factor * p for v, p in zip(a[r], a[col])]
    return [row[n:] for row in a]


def fit(observations):
    """MAP estimate by Newton's method. observations: (x, y, weight). Returns (mean, covariance),
    the covariance from the Laplace approximation."""
    mu = [mean for mean, _ in PRIOR.values()]
    precision = [1 / sd ** 2 for _, sd in PRIOR.values()]
    k = len(PRIOR)

    def objective(w):
        total = -sum(p * (a - m) ** 2 / 2 for a, m, p in zip(w, mu, precision))
        for x, y, weight in observations:
            p = min(max(predict(w, x), 1e-12), 1 - 1e-12)
            total += weight * (y * math.log(p) + (1 - y) * math.log(1 - p))
        return total

    def derivatives(w):
        grad = [-p * (a - m) for a, m, p in zip(w, mu, precision)]
        hess = [[precision[i] * (i == j) for j in range(k)] for i in range(k)]
        for x, y, weight in observations:
            p = predict(w, x)
            for i in range(k):
                if x[i]:
                    grad[i] += weight * (y - p) * x[i]
                    for j in range(k):
                        hess[i][j] += weight * p * (1 - p) * x[i] * x[j]
        return grad, hess

    w = list(mu)
    for _ in range(100):  # concave, so it settles, usually in under ten steps
        grad, hess = derivatives(w)
        inverse = invert(hess)
        step = [sum(inverse[i][j] * grad[j] for j in range(k)) for i in range(k)]
        size, current = 1.0, objective(w)
        while size > 1e-4 and objective([a + size * s for a, s in zip(w, step)]) < current:
            size /= 2
        w = [a + size * s for a, s in zip(w, step)]
        if max(abs(size * s) for s in step) < 1e-7:
            return w, invert(derivatives(w)[1])
    raise ArithmeticError("the solve model did not converge")


def poisson_binomial(probs):
    """Distribution of the number of successes among independent trials."""
    dist = [1.0]
    for p in probs:
        dist = [a * (1 - p) + b * p for a, b in zip(dist + [0.0], [0.0] + dist)]
    return dist


def p_in_band(probs):
    low, high = config.TARGET_BAND
    return sum(poisson_binomial(probs)[low:high + 1])
