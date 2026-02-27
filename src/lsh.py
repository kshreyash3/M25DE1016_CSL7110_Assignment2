def optimize_lsh_params(t, target_tau):
    best_r, best_b, min_diff = 0, 0, float('inf')
    for b in range(1, t + 1):
        if t % b == 0:
            r = t // b
            estimated_tau = (1 / b) ** (1 / r)
            diff = abs(estimated_tau - target_tau)
            if diff < min_diff:
                min_diff, best_r, best_b = diff, r, b
    return best_r, best_b

def lsh_probability(s, r, b):
    # Evaluates f(s) = 1 - (1 - s^b)^r 
    return 1 - (1 - s**b)**r