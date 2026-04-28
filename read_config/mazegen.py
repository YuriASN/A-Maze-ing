"""Maze creation and generation algorithms implementation.

This module creates an empty maze with the 42 pattern inside and
provides implementations of maze generation algorithms including
Wilson's algorithm for initial path creation and recursive backtracking for
filling the remaining maze space. Both algorithms ensure valid, connected
mazes.

Classes:
    Maze: Initializes an empty maze with the 42 pattern inside.
    Algorithm: Base class providing common maze generation utilities.
    AlgorithmWilson: Implements Wilson's algorithm for maze generation.
    AlgorithmRecursive: Implements recursive backtracking for
                        maze generation or completion.
"""

import random
import time
from screen_output import DisplayAscii, put_cell, put_maze
from typing import Any


class Maze:
    """Initialize an empty maze with exterior walls and 42 pattern.

    This class creates the base maze structure with all exterior walls set
    and the special 42 pattern drawn inside using fully closed cells.

    Attributes:
        width (int): Width of the maze in cells.
        height (int): Height of the maze in cells.
        maze (list[list[int]]): 2D grid where each cell is an integer
                                representing wall configuration.
    """

    def __init__(self, width: int, height: int) -> None:
        """Initialize maze structure with given dimensions and exterior walls.

        Creates a maze grid of specified dimensions with cells initialized to
        0, then adds walls on all exterior borders (north, south, east, west).

        Args:
            width (int): Width of the maze in cells. Minimum 8.
            height (int): Height of the maze in cells. Minimum 6.
        """
        self.width = width
        self.height = height
        self.maze = [
            [0 for _ in range(self.width)] for _ in range(self.height)
        ]
        for i in range(self.height):
            self.maze[i][0] += 8
            self.maze[i][self.width - 1] += 2
        for i in range(self.width):
            self.maze[0][i] += 1
            self.maze[self.height - 1][i] += 4

    def add_walls(self, y: int, x: int) -> None:
        """Add walls to a cell and update neighboring cell wall configurations.

        Sets all four walls (north, east, south, west) to a given cell,
        and updates the corresponding wall bits in neighboring cells to
        maintain grid coherence.
        Also marks cell with visited flag (bit 4), and 42 flag (bit 5).

        Args:
            y (int): Y-coordinate of the cell to wall.
            x (int): X-coordinate of the cell to wall.
        """
        walls = 15
        if walls & 1 and y > 0:
            self.maze[y - 1][x] |= 4
        if walls & 2 and x < self.width - 1:
            self.maze[y][x + 1] |= 8
        if walls & 4 and y < self.height - 1:
            self.maze[y + 1][x] |= 1
        if walls & 8 and x > 0:
            self.maze[y][x - 1] |= 2
        self.maze[y][x] = walls + 16 + 32

    def create_42(self) -> None:
        """Draw the special 42 pattern in the center of the maze.

        Calculates the center coordinates of the maze and creates a 42-shaped
        pattern using fully closed cells. This pattern must be visible when
        the maze is visually represented.
        """

        w = self.width // 2 - (self.width == 8)
        h = self.height // 2 - (self.height == 6)
        self.add_walls(h - 2, w - 3)
        self.add_walls(h - 1, w - 3)
        self.add_walls(h, w - 3)
        self.add_walls(h, w - 2)
        self.add_walls(h, w - 1)
        self.add_walls(h + 1, w - 1)
        self.add_walls(h + 2, w - 1)

        self.add_walls(h - 2, w + 1)
        self.add_walls(h - 2, w + 2)
        self.add_walls(h - 2, w + 3)
        self.add_walls(h - 1, w + 3)
        self.add_walls(h, w + 3)
        self.add_walls(h, w + 2)
        self.add_walls(h, w + 1)
        self.add_walls(h + 1, w + 1)
        self.add_walls(h + 2, w + 1)
        self.add_walls(h + 2, w + 2)
        self.add_walls(h + 2, w + 3)


class Algorithm:
    """Base class for maze generation algorithms.

    Provides common functionality for maze generation including wall
    manipulation, direction calculation, path recording, and maze validation.

    Attributes:
        grid (list[list[int]]): The maze grid with wall configuration bits.
        entry (tuple[int, int]): Entry point coordinates (y, x).
        exit (tuple[int, int]): Exit point coordinates (y, x).
        path (list[int]): List of direction codes representing solution path.
        seed (str): Random seed for reproducibility (int as string or empty).
        path_str (str): String representation of path (N/S/E/W characters).
    """

    def __init__(self, grid: list[list[int]], entry: tuple[int, int],
                 exit: tuple[int, int], seed: str,
                 path: list[int] = []) -> None:
        """Initialize maze algorithm with grid and constraints.

        Args:
            grid (list[list[int]]): Maze grid with wall configuration bits.
            entry (tuple[int, int]): Entry coordinates as (y, x).
            exit (tuple[int, int]): Exit coordinates as (y, x).
            seed (str): Random seed as string (int value or empty string).
            path (list[int]): Optional existing path from entry to exit.
        """
        self.grid = grid
        self.entry = entry
        self.exit = exit
        self.path = path
        self.seed = seed
        self.path_str = ""
        if path != []:
            self.save_path(path)

    def dir_available(self, y: int, x: int,
                      grid: list[list[int]]) -> list[int]:
        """Get available movement directions from a cell.

        Returns directions from a cell where there are no walls and where
        the adjacent cell has not been visited yet (visit flag bit 4 not set).

        Args:
            y (int): Y-coordinate of current cell.
            x (int): X-coordinate of current cell.
            grid (list[list[int]]): Current maze grid state.

        Returns:
            list[int]: List of available direction bits (0=N, 1=E, 2=S, 3=W).
        """
        dir = []
        moves = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        for i in range(4):
            dy, dx = moves[i]
            if grid[y][x] & 1 << i == 0:
                if not grid[y + dy][x + dx] & 16:
                    dir.append(i)
        return dir

    def break_wall(self, y: int, x: int, grid: list[list[int]]) -> list[int]:
        """Get directions where unvisited cells exist beyond current
        cell's walls.

        Used for breaking out of dead-ends. Returns directions pointing to
        unvisited cells, ignoring wall configuration.

        Args:
            y (int): Y-coordinate of current cell.
            x (int): X-coordinate of current cell.
            grid (list[list[int]]): Current maze grid state.

        Returns:
            list[int]: List of directions with unvisited adjacent cells.
        """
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
        """Check if all maze cells have been visited.

        Counts cells with the visited flag (bit 4) set to determine
        if the entire maze has been explored.

        Args:
            grid (list[list[int]]): Current maze grid state.

        Returns:
            bool: True if all cells visited, False otherwise.
        """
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

    def save_path(self, dir: list[int]) -> None:
        """Convert direction list to string representation.

        Transforms a list of direction codes into a string of direction
        characters suitable for output and display.

        Args:
            dir (list[int]): List of direction codes (0=N, 1=E, 2=S, 3=W).
        """
        for i in dir:
            if 2**i == 1:
                self.path_str += 'N'
            if 2**i == 2:
                self.path_str += 'E'
            if 2**i == 4:
                self.path_str += 'S'
            if 2**i == 8:
                self.path_str += 'W'

    def add_remove_walls(self, try_grid: list[list[int]], y: int, x: int,
                         dir: list[int], add: bool = True,
                         last: bool = False) -> None:
        """Add or remove walls between current cell and its neighbors.

        Modifies the wall configuration in the current cell and updates
        neighboring cells to maintain maze coherence. Can be used to open
        passages or close them.

        Args:
            try_grid (list[list[int]]): Maze grid to modify.
            y (int): Y-coordinate of current cell.
            x (int): X-coordinate of current cell.
            dir (list[int]): List of direction codes for the path.
            add (bool): If True, add walls; if False, remove walls.
            last (bool): If True, mark cell as end point (exit).
        """
        if add:
            if last:
                walls = 1 << ((dir[-1] + 2) % 4)
                # try_grid[y][x] += 16 - apagar se tiver bom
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


class AlgorithmWilson(Algorithm):
    """Wilson's algorithm for finding initial maze path.

    Generates a random path from entry to exit using Wilson's algorithm.
    This path guarantees connectivity and is then used as the basis for
    completing the rest of the maze with recursive backtracking.
    """

    def __init__(self, grid: list[list[int]], entry: tuple[int, int],
                 exit: tuple[int, int], seed: str,
                 path: list[int] = []) -> None:
        """Initialize Wilson's algorithm instance.

        Args:
            grid (list[list[int]]): Initial maze grid structure.
            entry (tuple[int, int]): Entry coordinates as (y, x).
            exit (tuple[int, int]): Exit coordinates as (y, x).
            seed (str): Random seed for reproducibility.
            path (list[int]): Optional pre-existing path.
        """
        super().__init__(grid, entry, exit, seed, path)

    def first_path(self, animated: int = 0,
                   win: Any = None) -> list[list[int]]:
        """Generate path from entry to exit using randomized path finding.

        Finds a valid path through maze using a try-and-error approach with
        backtracking until a complete path is found.

        Args:
            animated: If isn't 0, display animation of path generation,
            using 1 for ascii and 2 for mlx.
            win: ### descrever argumento

        Returns:
            list[list[int]]: Complete maze grid with solved path.
        """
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
                self.add_remove_walls(try_grid, y, x, dir)
                y += dy
                x += dx
            else:
                y = self.entry[0]
                x = self.entry[1]
                try_grid = [row[:] for row in self.grid]
                dir = []
                if animated == 2:
                    win.slow_maze = [row[:] for row in self.grid]
                    win.mlx.mlx_clear_window(win.ptr, win.window)
                    win.put_key_info()
                    put_maze(win)
            if animated == 1:
                time.sleep(0.1)
                DisplayAscii(try_grid, self.entry, self.exit,
                             '').render(position=(y, x))
            elif animated == 2:
                for row in range(win.prog.maze.height):
                    for col in range(win.prog.maze.width):
                        if win.slow_maze[row][col] != try_grid[row][col]:
                            win.slow_maze[row][col] = try_grid[row][col]
                            put_cell(win, row, col)
        self.add_remove_walls(try_grid, y, x, dir, last=True)
        try_grid[y][x] += 16    # coloquei aqui, ver se está bom, retirei cima
        self.save_path(dir)
        self.path = dir
        for i in range(len(try_grid)):
            for j in range(len(try_grid[i])):
                self.grid[i][j] = try_grid[i][j]
        return try_grid


class AlgorithmRecursive(Algorithm):
    """Recursive backtracking algorithm for completing or fully generate maze.

    Fills remaining unvisited maze cells starting from the entry point, using
    recursive backtracking to create a fully connected maze with no loops.
    Or create a maze from zero.
    """

    def __init__(self, grid: list[list[int]], entry: tuple[int, int],
                 exit: tuple[int, int], seed: str,
                 path: list[int] = []) -> None:
        """Initialize recursive backtracking algorithm instance.

        Args:
            grid (list[list[int]]): Maze grid with initial path from Wilson.
            entry (tuple[int, int]): Entry coordinates as (y, x).
            exit (tuple[int, int]): Exit coordinates as (y, x).
            seed (str): Random seed for reproducibility.
            path (list[int]): Initial path from Wilson's algorithm or empty.
        """
        super().__init__(grid, entry, exit, seed, path)

    def create_all_maze(self, animated: int = 0,
                        win: Any = None) -> list[list[int]]:
        """Complete maze by filling all unvisited cells.

        Recursively explores and carves passages through all unvisited cells,
        backtracking when dead-ends are reached. Creates a fully connected
        and valid maze structure.

        Args:
            animated: If isn't 0, display animation of maze generation,
            using 1 for ascii and 2 for mlx.
            win: ### descrever argumento

        Returns:
            list[list[int]]: Complete fully-carved maze grid.
        """
        moves = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        y = self.entry[0]
        x = self.entry[1]
        try_grid = [row[:] for row in self.grid]
        try_path = []
        for p in self.path:
            try_path.append(p)
        dir: list[int] = []
        if self.seed != "":
            random.seed(int(self.seed))
        while not self.check_maze(try_grid):
            if not try_grid[y][x] & 16:
                try_grid[y][x] += 16
            if self.path == []:
                if tuple((y, x)) == self.exit:
                    for d in dir:
                        self.path.append(d)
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
                dy, dx = moves[try_path.pop(0)]
                y += dy
                x += dx
            if animated == 1:
                time.sleep(0.1)
                DisplayAscii(try_grid, self.entry, self.exit,
                             '').render(position=(y, x))
            elif animated == 2:
                for row in range(win.prog.maze.height):
                    for col in range(win.prog.maze.width):
                        if win.slow_maze[row][col] != try_grid[row][col]:
                            win.slow_maze[row][col] = try_grid[row][col]
                            put_cell(win, row, col)
        for i in range(len(try_grid)):
            for j in range(len(try_grid[i])):
                self.grid[i][j] = try_grid[i][j]
        return try_grid
