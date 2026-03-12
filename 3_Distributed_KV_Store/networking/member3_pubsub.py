# -*- coding: utf-8 -*-
"""Member 3: Pub/Sub Server - Publisher-Subscriber messaging"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from shared_utils import save_data, load_data
except ImportError:
    sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    from shared_utils import save_data, load_data

from collections import defaultdict
import time

class PubSub:
    def __init__(self):
        self.subscribers = defaultdict(list)
        self.messages = defaultdict(list)
        self.load_state()
    
    def subscribe(self, channel, subscriber_id):
        if subscriber_id not in self.subscribers[channel]:
            self.subscribers[channel].append(subscriber_id)
            self.save_state()
            return True
        return False
    
    def unsubscribe(self, channel, subscriber_id):
        if subscriber_id in self.subscribers[channel]:
            self.subscribers[channel].remove(subscriber_id)
            self.save_state()
            return True
        return False
    
    def publish(self, channel, message):
        msg_data = {
            'message': message,
            'timestamp': time.time()
        }
        self.messages[channel].append(msg_data)
        self.save_state()
        return len(self.subscribers[channel])
    
    def get_messages(self, channel, limit=10):
        return self.messages[channel][-limit:]
    
    def save_state(self):
        state = {
            'subscribers': dict(self.subscribers),
            'messages': dict(self.messages)
        }
        save_data('pubsub.json', state)
    
    def load_state(self):
        state = load_data('pubsub.json')
        if state:
            self.subscribers = defaultdict(list, state.get('subscribers', {}))
            self.messages = defaultdict(list, state.get('messages', {}))

if __name__ == "__main__":
    print("=" * 50)
    print("   MEMBER 3: PUB/SUB SERVER")
    print("=" * 50)
    
    pubsub = PubSub()
    print(f"\nPub/Sub server started")
    print(f"Loaded {len(pubsub.subscribers)} channels")
    
    while True:
        print("\n" + "=" * 50)
        print("COMMANDS: SUB | UNSUB | PUB | GET | CHANNELS | QUIT")
        cmd = input("Enter command: ").strip().upper()
        
        if cmd == "SUB":
            channel = input("Channel: ")
            sub_id = input("Subscriber ID: ")
            if pubsub.subscribe(channel, sub_id):
                print(f"{sub_id} subscribed to '{channel}'")
            else:
                print(f"{sub_id} already subscribed")
                
        elif cmd == "UNSUB":
            channel = input("Channel: ")
            sub_id = input("Subscriber ID: ")
            if pubsub.unsubscribe(channel, sub_id):
                print(f"{sub_id} unsubscribed from '{channel}'")
            else:
                print(f"{sub_id} not found")
                
        elif cmd == "PUB":
            channel = input("Channel: ")
            message = input("Message: ")
            count = pubsub.publish(channel, message)
            print(f"Published to {count} subscribers on '{channel}'")
            
        elif cmd == "GET":
            channel = input("Channel: ")
            messages = pubsub.get_messages(channel)
            if messages:
                print(f"\nMessages in '{channel}' ({len(messages)}):")
                for i, msg in enumerate(messages, 1):
                    print(f"  {i}. {msg['message']}")
            else:
                print(f"No messages in '{channel}'")
                
        elif cmd == "CHANNELS":
            print(f"\nActive Channels:")
            for channel, subs in pubsub.subscribers.items():
                print(f"  {channel}: {len(subs)} subscribers {subs}")
                
        elif cmd == "QUIT":
            break
    
    print("\nPub/Sub server closed.")
