# -*- coding: utf-8 -*-
"""Member 3: Ranking Client - Search interface using TF-IDF"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from shared_utils import load_data
except ImportError:
    sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    from shared_utils import load_data

import math
from collections import Counter
import heapq

class Ranker:
    def __init__(self, inverted_index, documents):
        self.inverted_index = inverted_index
        self.documents = documents
        self.num_docs = len(documents)
    
    def tf_idf(self, query):
        query_terms = query.lower().split()
        scores = {}
        
        for term in query_terms:
            if term in self.inverted_index:
                idf = math.log(self.num_docs / len(self.inverted_index[term]))
                for doc_id in self.inverted_index[term]:
                    doc = self.documents[doc_id]
                    words = doc['text'].lower().split()
                    tf = Counter(words)[term] / len(words) if len(words) > 0 else 0
                    scores[doc_id] = scores.get(doc_id, 0) + tf * idf
        
        top_k = heapq.nlargest(10, scores.items(), key=lambda x: x[1])
        return [(self.documents[doc_id], score) for doc_id, score in top_k]

if __name__ == "__main__":
    print("=" * 50)
    print("   MEMBER 3: SEARCH RANKING CLIENT")
    print("=" * 50)
    
    # Load data from Member 2
    inverted_index = load_data('inverted_index.json')
    documents = load_data('documents.json')
    
    if not inverted_index or not documents:
        print("\nERROR: Index or documents not found!")
        print("Please run Member 1 (Crawler) and Member 2 (Indexer) first.")
        input("\nPress Enter to exit...")
        exit()
    
    print(f"\nLoaded index with {len(inverted_index)} terms")
    print(f"Loaded {len(documents)} documents")
    
    ranker = Ranker(inverted_index, documents)
    
    print("\nSEARCH ENGINE READY")
    print("=" * 50)
    
    while True:
        query = input("\nEnter search query (or 'quit' to exit): ").strip()
        if query.lower() == 'quit':
            break
        
        if not query:
            continue
        
        results = ranker.tf_idf(query)
        
        if results:
            print(f"\nFound {len(results)} results:")
            print("-" * 50)
            for i, (doc, score) in enumerate(results, 1):
                print(f"\n{i}. Score: {score:.4f}")
                print(f"   URL: {doc['url']}")
                print(f"   Text: {doc['text'][:80]}...")
        else:
            print("\nNo results found for your query.")
    
    print("\nSearch engine closed.")
