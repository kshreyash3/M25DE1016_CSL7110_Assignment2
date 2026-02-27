import numpy as np
from itertools import combinations
from src.kgrams import exact_jaccard
from src.minhash import generate_hash_functions, compute_minhash_signature, approx_jaccard

def load_movielens_data(filepath):
    # Process dataset of 943 users and 1682 movies
    user_movies = {}
    with open(filepath, 'r') as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) >= 2:
                user_id = int(parts[0])
                movie_id = int(parts[1])
                if user_id not in user_movies:
                    user_movies[user_id] = set()
                user_movies[user_id].add(str(movie_id))
    return user_movies

def get_ground_truth(user_movies, threshold):
    ground_truth = set()
    user_ids = sorted(list(user_movies.keys()))
    for u1, u2 in combinations(user_ids, 2):
        sim = exact_jaccard(user_movies[u1], user_movies[u2])
        if sim >= threshold:
            ground_truth.add((u1, u2))
    return ground_truth

def evaluate_minhash_run(user_movies, ground_truth, num_hashes, threshold):
    user_ids = sorted(list(user_movies.keys()))
    hashes = generate_hash_functions(num_hashes)
    
    signatures = {u: compute_minhash_signature(user_movies[u], hashes) for u in user_ids}
    
    predicted_pairs = set()
    for u1, u2 in combinations(user_ids, 2):
        sim = approx_jaccard(signatures[u1], signatures[u2])
        if sim >= threshold:
            predicted_pairs.add((u1, u2))
            
    fp = len(predicted_pairs - ground_truth)
    fn = len(ground_truth - predicted_pairs)
    return predicted_pairs, fp, fn

def lsh_candidate_pairs(signatures, b, r):
    # This function uses the Locality Sensitive Hashing banding technique
    candidates = set()
    user_ids = sorted(list(signatures.keys()))
    
    
    
    for band_idx in range(b):
        buckets = {}
        start_idx = band_idx * r
        end_idx = start_idx + r
        
        for uid in user_ids:
            # Hash the r rows of the current band into a bucket
            band_tuple = tuple(signatures[uid][start_idx:end_idx])
            bucket_hash = hash(band_tuple)
            if bucket_hash not in buckets:
                buckets[bucket_hash] = []
            buckets[bucket_hash].append(uid)
            
        for bucket_users in buckets.values():
            if len(bucket_users) > 1:
                # Any users hashing to the same bucket are candidates
                for pair in combinations(bucket_users, 2):
                    candidates.add(pair)
    return candidates

def evaluate_lsh_run(user_movies, ground_truth, num_hashes, b, r):
    user_ids = sorted(list(user_movies.keys()))
    hashes = generate_hash_functions(num_hashes)
    signatures = {u: compute_minhash_signature(user_movies[u], hashes) for u in user_ids}
    
    predicted_pairs = lsh_candidate_pairs(signatures, b, r)
    
    fp = len(predicted_pairs - ground_truth)
    fn = len(ground_truth - predicted_pairs)
    return fp, fn