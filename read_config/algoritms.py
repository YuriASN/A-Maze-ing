import random

class AlgorithmPrim:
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
        i = 0
        random.seed(27)
        while a:
            i += 1
            dir.append(random.randint(0, 3))
            dy, dx = moves[dir[-1]]
            if len(dir) > 1 and dir[-1] == ((dir[-2] + 2) % 4):
                dir.pop()
            elif self.grid[y][x] & 1 << dir[-1] != 0 or self.grid[y + dy][x + dx] & 1 << ((dir[-1] + 2) % 4) != 0:
                dir.pop()
            elif self.grid[y][x] & 1 << dir[-1] == 0 and self.grid[y + dy][x + dx] & 1 << ((dir[-1] + 2) % 4) == 0:
                if len(dir) > 1:
                    walls = 1 << ((dir[-2] + 2) %4) | 1 << dir[-1]
                else:
                    walls = 1 << dir[-1]
                self.grid[y][x] |= 15 ^ walls
                y += dy
                x += dx
            if i > 30:
                a = False
            if tuple((y + 1,x + 1)) == self.exit:
                print(y + 1, x + 1, self.exit)
                a = False
                print("CHEGOU!!!")
        print(dir)
        return self.grid




                

