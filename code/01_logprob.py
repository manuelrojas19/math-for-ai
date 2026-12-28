import math

p = [0.5, 0.2, 0.9]
logp = [math.log(v) for v in p]
total = sum(logp)
nll = -total / len(p)
print("log probabilities:", [round(v, 3) for v in logp])
print("total:            ", round(total, 3))
print("probability:      ", round(math.exp(total), 4))
print("average NLL:      ", round(nll, 3))
print("perplexity:       ", round(math.exp(nll), 3))

def logsumexp(values):
    m = max(values)
    return m + math.log(sum(math.exp(v - m) for v in values))

z = [-1000.0, -1001.0]
print("direct sum:       ", sum(math.exp(v) for v in z))
print("logsumexp:        ", round(logsumexp(z), 4))
