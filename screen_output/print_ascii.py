"""ASCII maze visualization and rendering module.

This module provides functionality to convert maze cell data (represented as
integers encoding wall configurations) into ASCII art representation for
terminal display. It supports displaying entry, exit, solution paths,
and animated rendering.

Constants:
    NORTH (int): Bit flag for north wall (1).
    EAST (int): Bit flag for east wall (2).
    SOUTH (int): Bit flag for south wall (4).
    WEST (int): Bit flag for west wall (8).
"""

from typing import List
from .make_output import OutputFile
from read_config import MazeGenerator
import time
import random

# Wall direction bit flags
NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


class DisplayAscii:
    """Convert maze grid cells to ASCII art and render with formatting.

    Transforms a maze represented as integers (encoding wall positions)
    into a 2D character grid suitable for terminal display. Handles rendering
    of walls, paths, entry/exit points, and animated path display.

    Attributes:
        maze (List[List[int]]): The maze grid with wall configuration bits.
        grid (List[List[str]]): The ASCII art representation of the maze.
        entry (tuple[int, int]): Entry point coordinates (y, x).
        exit (tuple[int, int]): Exit point coordinates (y, x).
        path (str): Solution path as string of directions (N/S/E/W).
    """

    def __init__(self, maze: List[List[int]], entry: tuple[int, int],
                 exit: tuple[int, int], path: str) -> None:
        """Initialize Display with maze data and metadata.

        Args:
            maze (List[List[int]]): 2D maze grid where each cell contains
                                   wall configuration bits.
            entry (tuple[int, int]): Entry coordinates as (y, x).
            exit (tuple[int, int]): Exit coordinates as (y, x).
            path (str): Solution path as string of directions (N/S/E/W).
        """
        self.maze = maze
        self.grid = self.build_grid()
        self.entry = entry
        self.exit = exit
        self.path = path

    def build_grid(self) -> List[List[str]]:
        """Convert maze integer representation to ASCII character grid.

        Transforms the numerical maze data into a 2D character grid where:
        - '+' represents cell corners
        - '-' represents horizontal walls
        - '|' represents vertical walls
        - 'X' represents the special 42 pattern cells
        - ' ' represents empty space

        Returns:
            List[List[str]]: 2D grid of ASCII characters representing the maze.
        """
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

    def entry_exit(self) -> None:
        """Place entry and exit on grid.

        Adds visual markers to the ASCII grid:
        - 'E' for entry point
        - 'S' for exit point
        """
        y = 2 * int(self.entry[0]) + 1
        x = 4 * int(self.entry[1]) + 2
        self.grid[y][x] = 'E'
        y = 2 * int(self.exit[0]) + 1
        x = 4 * int(self.exit[1]) + 2
        self.grid[y][x] = 'S'

    def display_path(self, path: bool = False) -> List[List[str]]:
        """Add solution path markers to the ASCII grid.

        Places directional arrow markers along the path from entry to exit.
        Can display the entire path at once or step-by-step with animation.

        Args:
            path (bool): If True, display path step-by-step with delays.
                       If False, display entire path at once.

        Returns:
            List[List[str]]: The grid with path markers added.
        """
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
            if path:
                time.sleep(0.15)
                for row in self.grid:
                    print(''.join(row))
        self.entry_exit()
        return self.grid

    def render(self, path: bool = False, colour: str = "\033[0m") -> None:
        """Render complete maze to terminal with all visual elements.

        Displays the complete maze in the terminal including walls, entry/exit,
        solution path, and optional color formatting.

        Args:
            path (bool): If True, animate path display step-by-step.
                       If False, display static maze.
            colour (str): ANSI color code to apply to maze output.
                         Default is reset code (no color).
        """
        self.entry_exit()
        for row in self.display_path(path):
            print(colour .join(row))
        if path:
            for row in self.grid:
                print(colour .join(row))


def run_ascii(m: MazeGenerator) -> None:
    """Run the maze generator with ASCII display in interactive mode.

    Displays the maze in ASCII format and provides an interactive menu for:
    - Regenerating mazes
    - Showing/hiding solution path
    - Showing path step-by-step
    - Rotating maze colors
    - Quitting the application
    """
    run = True
    animation = False
    col_i = 0
    if m.pairs['COLORS'] == 'cicle':
        colors = ["\033[0m", "\033[32m"]
    else:
        colors = ["\033[0m", "\033[32m", "\033[31m",
                  "\033[34m", "\033[35m", "\033[36m"]
    while run:
        path = False
        show = False
        m.empty_maze()
        m.put_42()
        if m.pairs['ALGORITHM'] == 'both':
            wilson_gen = m.wilson_algorithm()
            for grid in wilson_gen:
                if animation:
                    time.sleep(0.15)
                    DisplayAscii(grid, m.pairs['ENTRY'],
                                 m.pairs['EXIT'], '').render()
        recursive_gen = m.recursive_algorithm()
        for grid in recursive_gen:
            if animation:
                time.sleep(0.15)
                DisplayAscii(grid, m.pairs['ENTRY'],
                             m.pairs['EXIT'], '').render()
        display = True
        while run and display:
            if path:
                DisplayAscii(m.maze.maze, m.pairs['ENTRY'],
                             m.pairs['EXIT'],
                             m.path_str).render(show, colors[col_i])
            else:
                DisplayAscii(m.maze.maze, m.pairs['ENTRY'],
                             m.pairs['EXIT'],
                             '').render(show, colors[col_i])
            output = OutputFile(m.pairs)
            output.open_and_write(m.maze.maze, m.path_str)
            show = False
            animation = False
            print("\n=== A-Maze-ing ===")
            print("1 - Re-generate a new maze")
            print("2 - Re-generate a new maze step by step")
            print("3 - Show/Hide path from entry to exit")
            print("4 - Path show step by step")
            print("5 - Rotate maze colors")
            print("6 or else - Quit")
            choice = input("Choice? (1-6): ")
            if choice == "1":
                display = False
            elif choice == "2":
                animation = True
                display = False
            elif choice == "3":
                if path:
                    path = False
                else:
                    path = True
            elif choice == "4":
                if not path:
                    path = True
                show = True
            elif choice == "5":
                if m.pairs['COLORS'] == 'cicle':
                    col_i = (col_i + 1) % 2
                else:
                    col_i = random.choice([0, 1, 2, 3, 4, 5])
            else:
                print("\033[0m", end="")
                run = False
