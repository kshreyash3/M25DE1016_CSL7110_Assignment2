import os
from itertools import combinations

def exact_jaccard(set1, set2):
    if not set1 and not set2: return 1.0
    return len(set1.intersection(set2)) / len(set1.union(set2))

def get_char_kgrams(text, k):
    return set([text[i:i+k] for i in range(len(text) - k + 1)]) # Spaces count 

def get_word_kgrams(text, k):
    words = text.split()
    return set([' '.join(words[i:i+k]) for i in range(len(words) - k + 1)])

def process_documents(doc_paths):
    docs = {}
    for path in doc_paths:
        with open(path, 'r', encoding='utf-8') as f:
            docs[os.path.basename(path)] = f.read().strip().lower() # Lowercase only 
            
    kgram_sets = {'char_2': {}, 'char_3': {}, 'word_2': {}}
    for name, text in docs.items():
        kgram_sets['char_2'][name] = get_char_kgrams(text, 2) 
        kgram_sets['char_3'][name] = get_char_kgrams(text, 3) 
        kgram_sets['word_2'][name] = get_word_kgrams(text, 2) 
        
    return kgram_sets