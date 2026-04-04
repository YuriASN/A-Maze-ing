import random

class Algorithm:
    def __init__(self, grid: list[list[int]], entry: tuple, exit: tuple) -> None:
        self.grid = grid
        self.entry = entry
        self.exit = exit
    
    def first_path(self):
        moves = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        y = self.entry[0] - 1
        x = self.entry[1] - 1
        a = True
        dir = []
        while a:
            dir.append(random.randint(0, 3))
            if self.grid[y][x] & 2**dir[-1] == 0:
                dy, dx = moves[dir[-1]]
                if len(dir) > 1:
                    walls = 2**((dir[-2] + 2)%4) | 2**dir[-1]
                else:
                    walls = 2**dir[-1]
                print(self.grid[y][x], walls)
                self.grid[y][x] |= 15 ^ walls
                y += dy
                x += dx
            else:
                a = False
        print(dir)
        return self.grid
        
