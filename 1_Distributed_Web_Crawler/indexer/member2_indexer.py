# -*- coding: utf-8 -*-
"""Member 2: Indexer - Reads crawled data and builds inverted index"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from shared_utils import load_data, save_data
except ImportError:
    sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    from shared_utils import load_data, save_data

from collections import defaultdict
import hashlib

class BloomFilter:
    def __init__(self, size=10000):
        self.size = size
        self.bits = [0] * size
    
    def add(self, item):
        for i in range(3):
            idx = int(hashlib.md5(f"{item}{i}".encode()).hexdigest(), 16) % self.size
            self.bits[idx] = 1
    
    def contains(self, item):
        for i in range(3):
            idx = int(hashlib.md5(f"{item}{i}".encode()).hexdigest(), 16) % self.size
            if not self.bits[idx]:
                return False
        return True

class Indexer:
    def __init__(self):
        self.inverted_index = defaultdict(list)
        self.bloom = BloomFilter()
        self.documents = []
    
    def build_index(self, crawled_data):
        self.documents = crawled_data
        
        print("\nINDEXER SERVER STARTED")
        print("=" * 50)
        
        for doc in crawled_data:
            doc_id = doc['id']
            words = doc['text'].lower().split()
            unique_words = set(words)
            
            for word in unique_words:
                if len(word) > 2:  # Skip very short words
                    if not self.bloom.contains(word):
                        self.bloom.add(word)
                    if doc_id not in self.inverted_index[word]:
                        self.inverted_index[word].append(doc_id)
            
            print(f"Indexed: {doc['url']}")
        
        # Convert to regular dict for JSON serialization
        index_dict = dict(self.inverted_index)
        
        # Save index for Member 3 (Ranker)
        save_data('inverted_index.json', index_dict)
        save_data('documents.json', self.documents)
        
        print(f"\nBuilt index with {len(index_dict)} unique terms")
        print(f"Index saved to: shared_data/inverted_index.json")
        print("\nMember 3 can now run the RANKER to search!")
        
        return index_dict

if __name__ == "__main__":
    print("=" * 50)
    print("   MEMBER 2: INDEXER SERVER")
    print("=" * 50)
    
    # Load data from Member 1
    crawled_data = load_data('crawled_pages.json')
    
    if not crawled_data:
        print("\nERROR: No crawled data found!")
        print("Please run Member 1 (Crawler) first to generate data.")
        input("\nPress Enter to exit...")
        exit()
    
    print(f"\nLoaded {len(crawled_data)} crawled pages")
    
    indexer = Indexer()
    indexer.build_index(crawled_data)
    
    input("\nPress Enter to exit...")
