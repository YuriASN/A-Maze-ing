from typing import List

# podemos trocar
NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


class AsciiMazeRenderer_v3:
    def __init__(self, maze: List[List[str]]) -> None:
        self.maze = maze
        self.height = len(maze)
        self.width = len(maze[0]) if self.height > 0 else 0

    def build_grid(self) -> List[List[str]]:
        h = 2 * self.height + 1
        w = 4 * self.width + 1

        hexa = '0123456789ABCDEF'
        grid = [[' ' for _ in range(w)] for _ in range(h)]

        for i in range(h):
            for j in range(w):
                if i % 2 == 0 and j % 4 == 0:
                    grid[i][j] = '+'

        for i in range(self.height):
            for j in range(self.width):
                cell = self.maze[i][j]
                cell = hexa.find(cell)
                y = 2 * i + 1
                x = 4 * j + 2

                if cell & NORTH:
                    grid[y - 1][x - 1] = '-'
                    grid[y - 1][x] = '-'
                    grid[y - 1][x + 1] = '-'
                if cell & SOUTH:
                    grid[y + 1][x - 1] = '-'
                    grid[y + 1][x] = '-'
                    grid[y + 1][x + 1] = '-'
                if cell & WEST:
                    grid[y][x - 2] = '|'
                if cell & EAST:
                    grid[y][x + 2] = '|'
        return grid

    def render(self) -> None:
        for row in self.build_grid():
            print(''.join(row))


class Display:
    def __init__(self, maze: List[List[str]], entry: tuple, exit: tuple, path: str) -> None:
        self.grid = AsciiMazeRenderer_v3(maze).build_grid()
        self.entry = entry
        self.exit = exit
        self.path = path

    def entry_exit(self) -> List[List[str]]:
        y = 2 * int(self.entry[0]) - 1
        x = 4 * int(self.entry[1]) - 2
        self.grid[y][x] = 'E'
        y = 2 * int(self.exit[0]) - 1
        x = 4 * int(self.exit[1]) - 2
        self.grid[y][x] = 'S'
        return self.grid

    def display_path(self) -> List[List[str]]:
        y = 2 * int(self.entry[0]) - 1
        x = 4 * int(self.entry[1]) - 2
        good = 0

        for move in self.path:
            # podemos testar para ver se o caminho é valido
            # se o espaço [y][x] está vazio, mas supostamente está certo
            if move == 'N':
                if self.grid[y - 1][x] != ' ':
                    good += 1
                self.grid[y - 1][x] = '↑'
                self.grid[y - 2][x] = '↑'
                y -= 2
            if move == 'S':
                if self.grid[y + 1][x] != ' ':
                    good += 1
                self.grid[y + 1][x] = '↓'
                self.grid[y + 2][x] = '↓'
                y += 2
            if move == 'E':
                if self.grid[y][x + 2] != ' ':
                    good += 1
                self.grid[y][x + 1] = '→'
                self.grid[y][x + 2] = '→'
                self.grid[y][x + 3] = '→'
                self.grid[y][x + 4] = '→'
                x += 4
            if move == 'W':
                if self.grid[y][x - 2] != ' ':
                    good += 1
                self.grid[y][x - 1] = '←'
                self.grid[y][x - 2] = '←'
                self.grid[y][x - 3] = '←'
                self.grid[y][x - 4] = '←'
                x -= 4
        if y != 2 * int(self.exit[0]) - 1 or x != 4 * int(self.exit[1]) - 2:
            good += 1
        else:
            self.grid[y][x] = 'S'
        if good == 0:
            print("GOOD!")
        return self.grid

    def render(self) -> None:
        self.entry_exit()
        for row in self.display_path():
            print(''.join(row))
