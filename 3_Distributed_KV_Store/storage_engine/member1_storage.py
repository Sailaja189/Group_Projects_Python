# -*- coding: utf-8 -*-
"""Member 1: Storage Server - Key-Value store with TTL"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from shared_utils import save_data, load_data
except ImportError:
    sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    from shared_utils import save_data, load_data

import time

class KVStore:
    def __init__(self):
        self.store = {}
        self.ttl = {}
        self.load_from_disk()
    
    def set(self, key, value, ttl=None):
        self.store[key] = value
        if ttl:
            self.ttl[key] = time.time() + ttl
        else:
            self.ttl.pop(key, None)
        self.persist()
        return True
    
    def get(self, key):
        if key in self.ttl and time.time() > self.ttl[key]:
            del self.store[key]
            del self.ttl[key]
            self.persist()
            return None
        return self.store.get(key)
    
    def delete(self, key):
        self.store.pop(key, None)
        self.ttl.pop(key, None)
        self.persist()
    
    def persist(self):
        save_data('kv_store.json', {'store': self.store, 'ttl': self.ttl})
    
    def load_from_disk(self):
        data = load_data('kv_store.json')
        if data:
            self.store = data.get('store', {})
            self.ttl = data.get('ttl', {})
    
    def get_all_keys(self):
        # Clean expired keys
        expired = [k for k in self.ttl if time.time() > self.ttl[k]]
        for k in expired:
            self.delete(k)
        return list(self.store.keys())

if __name__ == "__main__":
    print("=" * 50)
    print("   MEMBER 1: STORAGE SERVER")
    print("=" * 50)
    
    kv = KVStore()
    print(f"\nStorage server started")
    print(f"Loaded {len(kv.store)} keys from disk")
    
    while True:
        print("\n" + "=" * 50)
        print("COMMANDS: SET | GET | DEL | KEYS | QUIT")
        cmd = input("Enter command: ").strip().upper()
        
        if cmd == "SET":
            key = input("Key: ")
            value = input("Value: ")
            ttl = input("TTL (seconds, press Enter for none): ")
            kv.set(key, value, int(ttl) if ttl else None)
            print(f"Stored: {key} = {value}")
            
        elif cmd == "GET":
            key = input("Key: ")
            value = kv.get(key)
            if value is not None:
                print(f"Value: {value}")
            else:
                print(f"Key not found or expired")
                
        elif cmd == "DEL":
            key = input("Key: ")
            kv.delete(key)
            print(f"Deleted: {key}")
            
        elif cmd == "KEYS":
            keys = kv.get_all_keys()
            print(f"Keys ({len(keys)}): {keys}")
            
        elif cmd == "QUIT":
            break
    
    print("\nStorage server closed.")
