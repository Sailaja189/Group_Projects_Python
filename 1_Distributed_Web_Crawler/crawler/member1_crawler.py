# -*- coding: utf-8 -*-
"""Member 1: Web Crawler Server - Crawls and saves data for indexer"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from shared_utils import save_data
except ImportError:
    sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    from shared_utils import save_data

from collections import deque
import time

class SimpleCrawler:
    def __init__(self, max_pages=10):
        self.visited = set()
        self.max_pages = max_pages
        self.crawled_data = []
    
    def crawl(self, start_url):
        queue = deque([start_url])
        
        # Simulate crawling with sample data
        sample_pages = [
            {'url': f'{start_url}/page1', 'text': 'python programming language tutorial for beginners', 'links': []},
            {'url': f'{start_url}/page2', 'text': 'java programming tutorial and examples', 'links': []},
            {'url': f'{start_url}/page3', 'text': 'web development with python django framework', 'links': []},
            {'url': f'{start_url}/page4', 'text': 'machine learning python tutorial', 'links': []},
            {'url': f'{start_url}/page5', 'text': 'data structures and algorithms in java', 'links': []},
        ]
        
        print("\nCRAWLER SERVER STARTED")
        print("=" * 50)
        
        for i, page in enumerate(sample_pages[:self.max_pages]):
            if page['url'] not in self.visited:
                self.visited.add(page['url'])
                self.crawled_data.append({'id': i, 'url': page['url'], 'text': page['text'], 'links': page['links']})
                print(f"Crawled: {page['url']}")
                time.sleep(0.5)
        
        # Save data for Member 2 (Indexer)
        save_data('crawled_pages.json', self.crawled_data)
        print(f"\nCrawled {len(self.crawled_data)} pages")
        print(f"Data saved to: shared_data/crawled_pages.json")
        print("\nMember 2 can now run the INDEXER to process this data!")
        
        return self.crawled_data

if __name__ == "__main__":
    print("=" * 50)
    print("   MEMBER 1: WEB CRAWLER SERVER")
    print("=" * 50)
    url = input("\nEnter starting URL (e.g., https://example.com): ").strip()
    if not url:
        url = "https://example.com"
    
    max_pages = input("Enter max pages to crawl (default 5): ").strip()
    max_pages = int(max_pages) if max_pages else 5
    
    crawler = SimpleCrawler(max_pages)
    crawler.crawl(url)
    
    input("\nPress Enter to exit...")
