import random
import time
from print_ascii import Display


class AlgorithmPrim:
    def __init__(self, grid: list[list[int]], entry: tuple,
                 exit: tuple, seed: str) -> None:
        self.grid = grid
        self.entry = entry
        self.exit = exit
        self.path = ""
        self.seed = seed

    def dir_available(self, y: int, x: int,
                      grid: list[list[int]]) -> list[int]:
        dir = []
        moves = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        for i in range(4):
            dy, dx = moves[i]
            if grid[y][x] & 1 << i == 0:
                if not grid[y + dy][x + dx] & 16:
                    dir.append(i)
        return dir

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

    def add_walls(self, try_grid: list[list[int]], y: int, x: int,
                  dir: list[int], last: bool = False) -> None:
        if last:
            walls = 1 << ((dir[-1] + 2) % 4)
        elif len(dir) > 1:
            walls = 1 << ((dir[-2] + 2) % 4) | 1 << dir[-1]
        else:
            walls = 1 << dir[-1]
        walls = 15 ^ walls
        if walls & 1 and y > 0:
            try_grid[y - 1][x] |= 4
        if walls & 2 and x < len(self.grid[0]) - 1:
            try_grid[y][x + 1] |= 8
        if walls & 4 and y < len(self.grid) - 1:
            try_grid[y + 1][x] |= 1
        if walls & 8 and x > 0:
            try_grid[y][x - 1] |= 2
        if last:
            try_grid[y][x] |= walls + 16
        else:
            try_grid[y][x] |= walls

    def first_path(self, animated: bool = False) -> list[list[int]]:
        moves = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        y = self.entry[0]
        x = self.entry[1]
        try_grid = [row[:] for row in self.grid]
        dir = []
        if self.seed != "":
            random.seed(int(self.seed))
        while tuple((y, x)) != self.exit:
            try_grid[y][x] += 16
            directions = self.dir_available(y, x, try_grid)
            if directions != []:
                dir.append(random.choice(directions))
                dy, dx = moves[dir[-1]]
                self.add_walls(try_grid, y, x, dir)
                y += dy
                x += dx
            else:
                y = self.entry[0]
                x = self.entry[1]
                try_grid = [row[:] for row in self.grid]
                dir = []
            if animated:
                time.sleep(0.25)
                Display(try_grid, self.entry, self.exit,
                        self.path).render(position=(y, x))
        self.add_walls(try_grid, y, x, dir, True)
        #walls = 1 << ((dir[-1] + 2) % 4)
        #try_grid[y][x] |= 15 ^ walls + 16
        self.save_path(dir)
        self.dir = dir
        for i in range(len(try_grid)):
            for j in range(len(try_grid[i])):
                self.grid[i][j] = try_grid[i][j]
        return try_grid


class AlgorithmRecursive:
    def __init__(self, grid: list[list[int]], entry: tuple, exit: tuple,
                 seed: str, path: list[int] = []) -> None:
        self.grid = grid
        self.entry = entry
        self.exit = exit
        self.path = path
        self.seed = seed
        if path != []:
            self.save_path(path)

    def dir_available(self, y: int, x: int,
                      grid: list[list[int]]) -> list[int]:
        dir = []
        moves = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        for i in range(4):
            dy, dx = moves[i]
            if grid[y][x] & 1 << i == 0:
                if grid[y + dy][x + dx] & 1 << ((i + 2) % 4) == 0:
                    if not grid[y + dy][x + dx] & 16:
                        dir.append(i)
        return dir

    def break_wall(self, y: int, x: int, grid: list[list[int]]) -> list[int]:
        dir = []
        moves = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        for i in range(4):
            dy, dx = moves[i]
            if y + dy < 0 or y + dy >= len(grid):
                pass
            elif x + dx < 0 or x + dx >= len(grid[0]):
                pass
            elif not grid[y + dy][x + dx] & 16:
                dir.append(i)
        return dir

    def check_maze(self, grid: list[list[int]]) -> bool:
        count = 0
        y = len(grid)
        x = len(grid[0])
        for i in range(y):
            for j in range(x):
                if grid[i][j] & 16 != 0:
                    count += 1
        if count == y * x:
            return True
        return False

    def add_remove_walls(self, try_grid: list[list[int]], y: int, x: int,
                         dir: list[int], add: bool = True) -> None:
        if add:
            if len(dir) > 1:
                walls = 1 << ((dir[-2] + 2) % 4) | 1 << dir[-1]
            else:
                walls = 1 << dir[-1]
            walls = 15 ^ walls
            if walls & 1 and y > 0:
                try_grid[y - 1][x] |= 4
            if walls & 2 and x < len(self.grid[0]) - 1:
                try_grid[y][x + 1] |= 8
            if walls & 4 and y < len(self.grid) - 1:
                try_grid[y + 1][x] |= 1
            if walls & 8 and x > 0:
                try_grid[y][x - 1] |= 2
            try_grid[y][x] |= walls
        else:
            walls = 1 << dir[-1]
            if walls & 1 and y > 0:
                try_grid[y - 1][x] -= 4
            if walls & 2 and x < len(self.grid[0]) - 1:
                try_grid[y][x + 1] -= 8
            if walls & 4 and y < len(self.grid) - 1:
                try_grid[y + 1][x] -= 1
            if walls & 8 and x > 0:
                try_grid[y][x - 1] -= 2
            try_grid[y][x] -= walls

    def save_path(self, dir: list[int]) -> None:
        self.path_save = ""
        for i in dir:
            if 2**i == 1:
                self.path_save += 'N'
            if 2**i == 2:
                self.path_save += 'E'
            if 2**i == 4:
                self.path_save += 'S'
            if 2**i == 8:
                self.path_save += 'W'

    def create_all_maze(self, animated: bool = False) -> list[list[int]]:
        moves = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        y = self.entry[0]
        x = self.entry[1]
        try_grid = [row[:] for row in self.grid]
        dir = []
        if self.seed != "":
            random.seed(int(self.seed))
        while not self.check_maze(try_grid):
            if not try_grid[y][x] & 16:
                try_grid[y][x] += 16
            if self.path == []:
                if tuple((y, x)) == self.exit:
                    self.path = dir
                    self.save_path(dir)
            directions = self.dir_available(y, x, try_grid)
            if directions == []:
                directions = self.break_wall(y, x, try_grid)
            if directions != []:
                dir.append(random.choice(directions))
                dy, dx = moves[dir[-1]]
                if directions != self.dir_available(y, x, try_grid):
                    self.add_remove_walls(try_grid, y, x, dir, add=False)
                else:
                    self.add_remove_walls(try_grid, y, x, dir)
                y += dy
                x += dx
            elif len(dir) > 0:
                dy, dx = moves[dir.pop()]
                y -= dy
                x -= dx
            else:
                dy, dx = moves[self.path.pop(0)]
                y += dy
                x += dx
            if animated:
                time.sleep(0.25)
                Display(try_grid, self.entry, self.exit,
                        "").render(position=(y, x))
        for i in range(len(try_grid)):
            for j in range(len(try_grid[i])):
                self.grid[i][j] = try_grid[i][j]
        return try_grid
