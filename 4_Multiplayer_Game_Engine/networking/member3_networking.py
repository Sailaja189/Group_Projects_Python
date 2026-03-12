# -*- coding: utf-8 -*-
"""Member 3: Networking Client - Event queue for multiplayer sync"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from shared_utils import save_data, load_data
except ImportError:
    sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    from shared_utils import save_data, load_data

from collections import deque
import time

class EventQueue:
    def __init__(self):
        self.events = deque()
        self.event_log = []
        self.load_events()
    
    def add_event(self, player_id, action, data):
        event = {
            'player_id': player_id,
            'action': action,
            'data': data,
            'timestamp': time.time()
        }
        self.events.append(event)
        self.event_log.append(event)
        self.save_events()
    
    def process_events(self):
        processed = []
        while self.events:
            event = self.events.popleft()
            processed.append(event)
        self.save_events()
        return processed
    
    def get_replay(self, player_id=None):
        if player_id:
            return [e for e in self.event_log if e['player_id'] == player_id]
        return self.event_log
    
    def save_events(self):
        save_data('events.json', {
            'pending': list(self.events),
            'log': self.event_log
        })
    
    def load_events(self):
        data = load_data('events.json')
        if data:
            self.events = deque(data.get('pending', []))
            self.event_log = data.get('log', [])

if __name__ == "__main__":
    print("=" * 50)
    print("   MEMBER 3: NETWORKING CLIENT")
    print("=" * 50)
    
    queue = EventQueue()
    print(f"\nEvent queue started")
    print(f"Loaded {len(queue.event_log)} events from history")
    
    # Load game state
    game_state = load_data('game_state.json')
    if game_state:
        print(f"Connected to game (Turn {game_state['turn']})")
    
    while True:
        print("\n" + "=" * 50)
        print("COMMANDS: ADD | PROCESS | REPLAY | PLAYERS | QUIT")
        cmd = input("Enter command: ").strip().upper()
        
        if cmd == "ADD":
            player = input("Player ID: ")
            action = input("Action (MOVE/ATTACK/CHAT): ").upper()
            data = input("Data: ")
            queue.add_event(player, action, data)
            print(f"Event added to queue")
            
        elif cmd == "PROCESS":
            events = queue.process_events()
            if events:
                print(f"\nProcessed {len(events)} events:")
                for e in events:
                    ts = time.strftime('%H:%M:%S', time.localtime(e['timestamp']))
                    print(f"  [{ts}] {e['player_id']}: {e['action']} - {e['data']}")
            else:
                print("No events to process")
                
        elif cmd == "REPLAY":
            player = input("Player ID (or press Enter for all): ").strip()
            player = player if player else None
            
            replay = queue.get_replay(player)
            if replay:
                print(f"\nREPLAY ({len(replay)} events):")
                for i, e in enumerate(replay, 1):
                    ts = time.strftime('%H:%M:%S', time.localtime(e['timestamp']))
                    print(f"  {i}. [{ts}] {e['player_id']}: {e['action']} - {e['data']}")
            else:
                print("No events in replay")
                
        elif cmd == "PLAYERS":
            if game_state:
                print(f"\nACTIVE PLAYERS:")
                for pid, pdata in game_state['players'].items():
                    print(f"  {pid}: Position ({pdata['x']}, {pdata['y']}), Health: {pdata['health']}")
            else:
                print("No game state loaded")
                
        elif cmd == "QUIT":
            break
    
    print("\nNetworking client closed.")
