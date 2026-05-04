"""Main module for the A-Maze-ing maze generator application.

This module orchestrates the entire maze generation process, including
configuration reading, maze creation and path finding.

Modules imported:
    - ReadConfig: Configuration file parsing and validation
    - AlgorithmWilson: Wilson's maze generation algorithm
    - AlgorithmRecursive: Recursive backtracking maze generation algorithm

Classes:
    Maze: Initializes an empty maze with optional 42 pattern inside.
    MazeGenerator: Main controller class for maze generation.

"""

from typing import Any, Dict, Generator
from .algoritms import AlgorithmWilson, AlgorithmRecursive
from .read_input import ReadConfig


class Maze:
    """Initialize an empty maze with exterior walls optionally 42 pattern.

    This class creates the base maze structure with all exterior walls set and
    optionally the special 42 pattern drawn inside using fully closed cells.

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
        Also marks cell with visited flag (bit 4).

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
        self.maze[y][x] = walls + 16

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


class MazeGenerator:
    """Main controller class for maze generation.

    This class orchestrates the configuration reading, maze generation using
    different algorithms, path finding.

    Attributes:
        pairs (Dict[str, Any]): Configuration parameters from config file.
        path_str (str): String representation of the solution path (N/S/E/W).
        path (list[int]): List of directions representing the solution path.
        maze (Maze): The maze object containing the grid.
        config (ReadConfig): The object for read and check configs.
    """

    def __init__(self) -> None:
        """Initialize the MazeGenerator with empty state."""
        self.pairs: Dict[str, Any] = {}
        self.path_str = ""
        self.path: list[int] = []

    def check_pairs(self, pairs: Any) -> bool:
        """Validate and load pairs.

        Parses the configuration file or a dict with the pairs keys=values
        already defined. Then validates its contents,
        and stores the configuration in self.pairs.

        Returns:
            bool: True if configuration is valid, False otherwise.

        Raises:
            Exception: If mandatory keys are missing in the dict input.
            Exception: If pairs is not a str or a dict.
        """
        if isinstance(pairs, dict):
            keys = ['WIDTH', 'HEIGHT', 'ENTRY', 'EXIT']
            for k in keys:
                if k not in pairs:
                    raise Exception(f"ERROR: {k} is mandatory! "
                                    + "- try in capitalize")
            if 'OUTPUT_FILE' not in pairs:
                pairs['OUTPUT_FILE'] = 'maze.txt'
            if 'PERFECT' not in pairs:
                pairs['PERFECT'] = "True"
            if "SEED" not in pairs:
                pairs['SEED'] = ""
            if "DISPLAY" not in pairs:
                pairs['DISPLAY'] = "ascii"
            if "ALGORITHM" not in pairs:
                pairs['ALGORITHM'] = 'recursive'
            if 'COLORS' not in pairs:
                pairs['COLORS'] = 'random'
        elif not isinstance(pairs, str):
            raise Exception("Please input either a file directory or a "
                            + "dict with the configurations")
        try:
            self.config = ReadConfig(pairs)
            self.pairs = self.config.return_configs()
        except Exception as e:
            print(e)
        return not self.pairs == {}

    def empty_maze(self) -> None:
        """Create an empty maze with exterior walls.

        Initializes a new Maze instance with dimensions from configuration.

        Raises:
            Exception: If configuration has not been loaded.
        """
        if self.pairs == {}:
            raise Exception(
                "Configuration not loaded. Run check_pairs() first!")
        self.maze = Maze(self.pairs['WIDTH'], self.pairs['HEIGHT'])
        self.path = []
        self.path_str = ""

    def put_42(self) -> None:
        """Create the 42 pattern inside the maze.

        Creates the 42 pattern inside the maze by putting walls in all
        directions in those cells.

        Raises:
            Exception: If entry or exit falls inside the 42 pattern.
        """
        if not hasattr(self, "maze"):
            self.empty_maze()
        if self.config.check_42() != []:
            raise Exception(f"The {self.config.check_42()} "
                            "falls inside 42 pattern")
        self.maze.create_42()

    def wilson_algorithm(self) -> Generator[list[list[int]], None, None]:
        """Generate maze path using Wilson's algorithm.

        Runs Wilson's algorithm to find a path from entry to exit.
        Can optionally display animation of the generation process.

        Yields:
            Current state of the maze generation in each iteration.
        """
        if not hasattr(self, "maze"):
            self.empty_maze()
        wilson = AlgorithmWilson(self.maze.maze, self.pairs['ENTRY'],
                                 self.pairs['EXIT'], self.pairs['SEED'])
        wilson_gen = wilson.first_path()
        for grid in wilson_gen:
            yield grid
        self.path_str = wilson.path_str
        self.path = wilson.path

    def recursive_algorithm(self) -> Generator[list[list[int]], None, None]:
        """Complete the maze using recursive backtracking algorithm.

        Fills the remaining maze cells using recursive backtracking, creating
        a complete and valid maze. Stores the solution path.

        Yields:
            Current state of the maze generation in each iteration.
        """
        if not hasattr(self, "maze"):
            self.empty_maze()
        recursive = AlgorithmRecursive(self.maze.maze, self.pairs['ENTRY'],
                                       self.pairs['EXIT'], self.pairs['SEED'],
                                       self.path)
        recursive_gen = recursive.create_all_maze()
        for grid in recursive_gen:
            yield grid
        self.path_str = recursive.path_str
        self.path = recursive.path
