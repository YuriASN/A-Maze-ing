import random

class AlgorithmPrim:
    def __init__(self, grid: list[list[int]], entry: tuple, exit: tuple) -> None:
        self.grid = grid
        self.entry = entry
        self.exit = exit
        self.path = None

    def dir_available(self, y: int, x: int) -> list[int]:
        dir = []
        moves = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        for i in range(4):
            dy, dx = moves[i]
            if self.grid[y][x] & 1 << i == 0:
                if self.grid[y + dy][x + dx] & 1 << ((i + 2) % 4) == 0:
                    dir.append(i)
        return dir


    def cell_is_available(self, y: int, x: int, dir: list[int]) -> bool:
        moves = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        dy, dx = moves[dir[-1]]
        if len(dir) > 1 and dir[-1] == ((dir[-2] + 2) % 4):
            return False
        if self.grid[y][x] & 1 << dir[-1] != 0:
            return False
        if self.grid[y + dy][x + dx] & 1 << ((dir[-1] + 2) % 4) != 0:
            return False
        return True

    def save_path(self, dir: list[int]) -> None:
        self.path = ""
        for i in dir:
            if 2**i == 1:
                self.path += 'N'
            if 2**i == 2:
                self.path += 'E'
            if 2**i == 4:
                self.path += 'S'
            if 2**i == 8:
                self.path += 'W'
    
    def first_path(self):
        moves = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        y = self.entry[0] - 1
        x = self.entry[1] - 1
        a = True
        dir = []
        i = 0
        # 6 chega ao fim
        random.seed(60)
        print(self.dir_available(y, x))
        while a:
            i += 1
            dir.append(random.randint(0, 3))
            dy, dx = moves[dir[-1]]
            if self.cell_is_available(y, x, dir):
                if len(dir) > 1:
                    walls = 1 << ((dir[-2] + 2) %4) | 1 << dir[-1]
                else:
                    walls = 1 << dir[-1]
                self.grid[y][x] |= 15 ^ walls
                y += dy
                x += dx
            else:
                dir.pop()
            if i > 55:
                a = False
            if tuple((y + 1,x + 1)) == self.exit:
                walls = 1 << ((dir[-1] + 2) %4)
                self.grid[y][x] |= 15 ^ walls
                self.save_path(dir)
                a = False
                print("CHEGOU!!!")
        print(dir)
        return self.grid