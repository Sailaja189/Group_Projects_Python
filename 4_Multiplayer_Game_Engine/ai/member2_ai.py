# -*- coding: utf-8 -*-
"""Member 2: AI Client - A* pathfinding for game NPCs"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from shared_utils import load_data
except ImportError:
    sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    from shared_utils import load_data

import heapq

class AStar:
    def __init__(self, grid_size):
        self.grid_size = grid_size
    
    def heuristic(self, a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])
    
    def get_neighbors(self, pos, occupied):
        x, y = pos
        neighbors = []
        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < self.grid_size and 0 <= ny < self.grid_size:
                if (nx, ny) not in occupied:
                    neighbors.append((nx, ny))
        return neighbors
    
    def find_path(self, start, goal, occupied):
        heap = [(0, start, [])]
        visited = set()
        
        while heap:
            _, current, path = heapq.heappop(heap)
            if current in visited:
                continue
            
            path = path + [current]
            if current == goal:
                return path
            
            visited.add(current)
            for neighbor in self.get_neighbors(current, occupied):
                if neighbor not in visited:
                    cost = len(path)
                    priority = cost + self.heuristic(neighbor, goal)
                    heapq.heappush(heap, (priority, neighbor, path))
        return []

if __name__ == "__main__":
    print("=" * 50)
    print("   MEMBER 2: AI PATHFINDING CLIENT")
    print("=" * 50)
    
    # Load game state from Member 1
    game_state = load_data('game_state.json')
    
    if game_state:
        print(f"\nLoaded game state (Turn {game_state['turn']})")
        print(f"Grid size: {game_state['grid_size']}x{game_state['grid_size']}")
        print(f"Players: {list(game_state['players'].keys())}")
        
        grid_size = game_state['grid_size']
        occupied = set((p['x'], p['y']) for p in game_state['players'].values())
    else:
        print("\nNo game state found, using default settings")
        grid_size = int(input("Enter grid size: "))
        occupied = set()
    
    astar = AStar(grid_size)
    
    while True:
        print("\n" + "=" * 50)
        print("AI PATHFINDING")
        
        start_input = input("Enter start position (x y) or 'quit': ").strip()
        if start_input.lower() == 'quit':
            break
        
        try:
            sx, sy = map(int, start_input.split())
            gx, gy = map(int, input("Enter goal position (x y): ").split())
            
            start = (sx, sy)
            goal = (gx, gy)
            
            if start in occupied or goal in occupied:
                print("Warning: Position occupied by player")
            
            path = astar.find_path(start, goal, occupied)
            
            if path:
                print(f"\nPath found ({len(path)} steps):")
                print(f"   {' -> '.join([f'({x},{y})' for x, y in path])}")
                
                # Visualize path
                print("\nPath Visualization:")
                grid = [['.' for _ in range(grid_size)] for _ in range(grid_size)]
                for x, y in occupied:
                    grid[y][x] = 'X'
                for x, y in path:
                    if (x, y) not in occupied:
                        grid[y][x] = '*'
                grid[sy][sx] = 'S'
                grid[gy][gx] = 'G'
                
                print("   " + " ".join([str(i) for i in range(grid_size)]))
                for i, row in enumerate(grid):
                    print(f"{i}  " + " ".join(row))
                print("\n   S=Start, G=Goal, *=Path, X=Player, .=Empty")
            else:
                print("No path found!")
                
        except Exception as e:
            print(f"Error: {e}")
    
    print("\nAI client closed.")
