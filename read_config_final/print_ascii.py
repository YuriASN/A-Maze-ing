from typing import List
import time

# podemos trocar
NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


class Display:
    """Transforms the numbers in the maze in a good
    output apresentacion for visualization."""
    def __init__(self, maze: List[List[int]], entry: tuple[int, int],
                 exit: tuple[int, int], path: str) -> None:
        self.maze = maze
        self.grid = self.build_grid()
        self.entry = entry
        self.exit = exit
        self.path = path

    def build_grid(self) -> List[List[str]]:
        """Build the grid of the maze."""
        height = len(self.maze)
        width = len(self.maze[0]) if height > 0 else 0
        h = 2 * height + 1
        w = 4 * width + 1

        grid = [[' ' for _ in range(w)] for _ in range(h)]

        for i in range(h):
            for j in range(w):
                if i % 2 == 0 and j % 4 == 0:
                    grid[i][j] = '+'

        for i in range(height):
            for j in range(width):
                cell = self.maze[i][j]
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
                if cell & 32:
                    grid[y][x - 1] = "X"
                    grid[y][x] = "X"
                    grid[y][x + 1] = "X"
        return grid

    def entry_exit_position(
            self, position: tuple[int, int] = (-1, -1)) -> List[List[str]]:
        """Add the entry "E", the exit "S"
        and the player "P" to the grid maze."""
        y = 2 * int(self.entry[0]) + 1
        x = 4 * int(self.entry[1]) + 2
        self.grid[y][x] = 'E'
        y = 2 * int(self.exit[0]) + 1
        x = 4 * int(self.exit[1]) + 2
        self.grid[y][x] = 'S'
        if position != (-1, -1):
            y = 2 * int(position[0]) + 1
            x = 4 * int(position[1]) + 2
            self.grid[y][x] = 'P'
        return self.grid

    def display_path(self, now: bool = False) -> List[List[str]]:
        """Adds the path to the grid maze.
        Either once or step by step."""
        y = 2 * int(self.entry[0]) + 1
        x = 4 * int(self.entry[1]) + 2
        good = 0
        for move in self.path:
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
            if now:
                time.sleep(0.25)
                for row in self.grid:
                    print(''.join(row))
        self.entry_exit_position()
        return self.grid

    def render(self, now: bool = False, colour: str = "\033[0m",
               position: tuple[int, int] = (-1, -1)) -> None:
        """Dislay everything in the terminal."""
        self.entry_exit_position(position)
        for row in self.display_path(now):
            print(colour .join(row))
        if now:
            for row in self.grid:
                print(colour .join(row))
