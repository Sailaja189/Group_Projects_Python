# -*- coding: utf-8 -*-
"""Member 1: Game Server - Manages game state and player movements"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from shared_utils import save_data, load_data
except ImportError:
    sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    from shared_utils import save_data, load_data

class GameState:
    def __init__(self, grid_size=10):
        self.grid = [[None for _ in range(grid_size)] for _ in range(grid_size)]
        self.players = {}
        self.grid_size = grid_size
        self.turn = 0
    
    def add_player(self, player_id, x, y):
        if 0 <= x < self.grid_size and 0 <= y < self.grid_size:
            if self.grid[y][x] is None:
                self.players[player_id] = {'x': x, 'y': y, 'health': 100}
                self.grid[y][x] = player_id
                return True
        return False
    
    def move_player(self, player_id, dx, dy):
        if player_id not in self.players:
            return False
        p = self.players[player_id]
        new_x, new_y = p['x'] + dx, p['y'] + dy
        if 0 <= new_x < self.grid_size and 0 <= new_y < self.grid_size:
            if self.grid[new_y][new_x] is None:
                self.grid[p['y']][p['x']] = None
                p['x'], p['y'] = new_x, new_y
                self.grid[new_y][new_x] = player_id
                self.turn += 1
                return True
        return False
    
    def display(self):
        print(f"\nGAME STATE (Turn {self.turn})")
        print("   " + " ".join([str(i) for i in range(self.grid_size)]))
        for i, row in enumerate(self.grid):
            print(f"{i}  " + " ".join([str(cell) if cell else '.' for cell in row]))
    
    def get_state(self):
        return {
            'players': self.players,
            'turn': self.turn,
            'grid_size': self.grid_size
        }
    
    def save_state(self):
        save_data('game_state.json', self.get_state())

if __name__ == "__main__":
    print("=" * 50)
    print("   MEMBER 1: GAME SERVER")
    print("=" * 50)
    
    grid_size = input("\nEnter grid size (default 10): ").strip()
    grid_size = int(grid_size) if grid_size else 10
    
    game = GameState(grid_size)
    print(f"\nGame server started ({grid_size}x{grid_size} grid)")
    
    # Add players
    num_players = int(input("Number of players: "))
    for i in range(num_players):
        player_id = input(f"Player {i+1} ID: ")
        x, y = map(int, input(f"Starting position for {player_id} (x y): ").split())
        if game.add_player(player_id, x, y):
            print(f"{player_id} added at ({x}, {y})")
        else:
            print(f"Invalid position")
    
    game.display()
    game.save_state()
    
    moves = {'w': (0, -1), 's': (0, 1), 'a': (-1, 0), 'd': (1, 0)}
    
    while True:
        print("\n" + "=" * 50)
        player_id = input("Player ID to move (or 'quit'): ").strip()
        if player_id.lower() == 'quit':
            break
        
        if player_id not in game.players:
            print("Player not found")
            continue
        
        move = input(f"Move {player_id} (w/a/s/d): ").lower()
        if move in moves:
            dx, dy = moves[move]
            if game.move_player(player_id, dx, dy):
                game.display()
                game.save_state()
                print(f"{player_id} moved")
                print("State saved for AI and Networking modules")
            else:
                print("Invalid move")
    
    print("\nGame server closed.")
