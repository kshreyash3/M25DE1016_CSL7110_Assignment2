import random
import binascii

def generate_hash_functions(num_hashes, m=100000): # m > 10,000 
    p = 4294967311 
    return [(random.randint(1, p - 1), random.randint(0, p - 1), p, m) for _ in range(num_hashes)]

def compute_minhash_signature(kgram_set, hash_funcs):
    signature = []
    for a, b, p, m in hash_funcs:
        min_hash = float('inf')
        for kgram in kgram_set:
            x = binascii.crc32(kgram.encode('utf-8')) & 0xffffffff
            h_val = ((a * x + b) % p) % m
            if h_val < min_hash:
                min_hash = h_val
        signature.append(min_hash)
    return signature

def approx_jaccard(sig1, sig2):
    matches = sum(1 for a, b in zip(sig1, sig2) if a == b)
    return matches / len(sig1)