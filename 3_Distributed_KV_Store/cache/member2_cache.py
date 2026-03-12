# -*- coding: utf-8 -*-
"""Member 2: Cache Client - LRU Cache layer on top of storage"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from shared_utils import load_data
except ImportError:
    sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    from shared_utils import load_data

from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity=5):
        self.cache = OrderedDict()
        self.capacity = capacity
        self.hits = 0
        self.misses = 0
    
    def get(self, key):
        if key in self.cache:
            self.cache.move_to_end(key)
            self.hits += 1
            return self.cache[key]
        
        # Cache miss - try to load from storage
        storage_data = load_data('kv_store.json')
        if storage_data and key in storage_data.get('store', {}):
            value = storage_data['store'][key]
            self.put(key, value)
            self.misses += 1
            return value
        
        self.misses += 1
        return None
    
    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            evicted = self.cache.popitem(last=False)
            print(f"  Evicted: {evicted[0]}")
    
    def size(self):
        return len(self.cache)
    
    def stats(self):
        total = self.hits + self.misses
        hit_rate = (self.hits / total * 100) if total > 0 else 0
        return {
            'hits': self.hits,
            'misses': self.misses,
            'hit_rate': hit_rate,
            'size': self.size()
        }

if __name__ == "__main__":
    print("=" * 50)
    print("   MEMBER 2: LRU CACHE CLIENT")
    print("=" * 50)
    
    capacity = input("\nEnter cache capacity (default 5): ").strip()
    capacity = int(capacity) if capacity else 5
    
    cache = LRUCache(capacity)
    print(f"\nCache initialized with capacity: {capacity}")
    print("Cache will fetch from Member 1's storage on miss")
    
    while True:
        print("\n" + "=" * 50)
        print("COMMANDS: GET | PUT | STATS | CLEAR | QUIT")
        cmd = input("Enter command: ").strip().upper()
        
        if cmd == "PUT":
            key = input("Key: ")
            value = input("Value: ")
            cache.put(key, value)
            print(f"Cached: {key}")
            
        elif cmd == "GET":
            key = input("Key: ")
            value = cache.get(key)
            if value is not None:
                print(f"Value: {value}")
            else:
                print(f"Key not found in cache or storage")
                
        elif cmd == "STATS":
            stats = cache.stats()
            print(f"\nCACHE STATISTICS:")
            print(f"   Hits: {stats['hits']}")
            print(f"   Misses: {stats['misses']}")
            print(f"   Hit Rate: {stats['hit_rate']:.1f}%")
            print(f"   Current Size: {stats['size']}/{capacity}")
            print(f"   Keys: {list(cache.cache.keys())}")
            
        elif cmd == "CLEAR":
            cache.cache.clear()
            print("Cache cleared")
            
        elif cmd == "QUIT":
            break
    
    print("\nCache client closed.")
