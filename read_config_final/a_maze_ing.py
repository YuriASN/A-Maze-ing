"""Main module for the A-Maze-ing maze generator application.

This module orchestrates the entire maze generation process, including
configuration reading, maze creation, path finding, and display. It provides
a command-line interface for interactive maze generation and exploration.

Modules imported:
    - ReadConfig: Configuration file parsing and validation
    - Display: ASCII maze visualization
    - Maze: Maze data structure initialization
    - AlgorithmPrim: Prim's maze generation algorithm
    - AlgorithmRecursive: Recursive backtracking maze generation algorithm
    - OutputFile: File output for maze data
"""

from typing import Any, Dict
from read_input import ReadConfig
from print_ascii import Display
from create_maze import Maze
from algoritms import AlgorithmPrim, AlgorithmRecursive
from valid_output import OutputFile
import sys


class MazeGenerator:
    """Main controller class for maze generation and display.

    This class orchestrates the configuration reading, maze generation using
    different algorithms, path finding, and interactive display of the maze.

    Attributes:
        pairs (Dict[str, Any]): Configuration parameters from config file.
        path_str (str): String representation of the solution path (N/S/E/W).
        path (list[int]): List of directions representing the solution path.
        maze (Maze): The maze object containing the grid.
    """

    def __init__(self) -> None:
        """Initialize the MazeGenerator with empty state."""
        self.pairs: Dict[str, Any] = {}
        self.path_str = ""
        self.path: list[int] = []

    def check_pairs(self) -> bool:
        """Validate and load configuration from command-line arguments.

        Parses the configuration file provided as command-line argument,
        validates its contents, and stores the configuration in self.pairs.

        Returns:
            bool: True if configuration is valid, False otherwise.

        Raises:
            Exception: If command-line arguments are invalid or configuration
                       file cannot be parsed.
        """
        if len(sys.argv) != 2:
            print("Please input a valid format: "
                  + "python3 a_maze_ing.py config_file")
            return False
        try:
            self.pairs = ReadConfig(sys.argv[1]).return_configs()
        except Exception as e:
            print(e)
        return not self.pairs == {}

    def empty_maze(self) -> None:
        """Create an empty maze with exterior walls and 42 pattern.

        Initializes a new Maze instance with dimensions from configuration
        and adds the 42 pattern to the maze.

        Raises:
            Exception: If configuration has not been loaded.
        """
        if not self.pairs:
            raise Exception(
                "Configuration not loaded. Run check_pairs() first!")
        self.maze = Maze(self.pairs['WIDTH'], self.pairs['HEIGHT'])
        self.maze.create_42()
        self.path = []
        self.path_str = []

    def prim_algorithm(self, animation: int = 0, win: Any = None) -> None:
        """Generate maze path using Prim's algorithm.

        Runs Prim's algorithm to find a path from entry to exit. Can optionally
        display animation of the generation process.

        Args:
            animation (bool): If True, display step-by-step
                              animation of path generation.
        """
        prim = AlgorithmPrim(self.maze.maze, self.pairs['ENTRY'],
                             self.pairs['EXIT'], self.pairs['SEED'])
        prim.first_path(animation, win)
        self.path_str = prim.path_str
        self.path = prim.path

    def recursive_algorithm(self, animation: int = 0, win: Any = None) -> None:
        """Complete the maze using recursive backtracking algorithm.

        Fills the remaining maze cells using recursive backtracking, creating
        a complete and valid maze. Stores the solution path.

        Args:
            animation: If isn't 0, display step-by-step an animation of
            the maze generation.
        """
        r = AlgorithmRecursive(self.maze.maze, self.pairs['ENTRY'],
                               self.pairs['EXIT'], self.pairs['SEED'],
                               self.path)
        r.create_all_maze(animation, win)
        self.path_str = r.path_str
        self.path = r.path

    def run_ascii(self, algorithm: str) -> None:
        """Run the maze generator with ASCII display in interactive mode.

        Displays the maze in ASCII format and provides an interactive menu for:
        - Regenerating mazes
        - Showing/hiding solution path
        - Showing path step-by-step
        - Rotating maze colors
        - Quitting the application

        Args:
            algorithm (str): Which algorithm to use ('both' or 'recursive').
        """
        run = True
        animation = False
        colours = ["\033[0m", "\033[32m", "\033[31m"]
        i = 0
        while run:
            path = False
            show = False
            self.empty_maze()
            if algorithm == 'both':
                self.prim_algorithm(animation)
            self.recursive_algorithm(animation)
            display = True
            while run and display:
                if path:
                    Display(self.maze.maze, self.pairs['ENTRY'],
                            self.pairs['EXIT'],
                            self.path_str).render(show, colours[i])
                else:
                    Display(self.maze.maze, self.pairs['ENTRY'],
                            self.pairs['EXIT'], '').render(show, colours[i])
                output = OutputFile(self.pairs)
                output.open_and_write(self.maze.maze, self.path_str)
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
                    show = True
                elif choice == "5":
                    i = (i + 1) % 3
                else:
                    run = False

    def choose_and_run(self) -> None:
        """Main entry point: validate config and run appropriate display mode.

        Loads configuration, validates it, and runs the maze generator with
        the appropriate display mode (ASCII or MLX).
        """
        from window import display_mlx  #fix proper circular import
        if self.check_pairs():
            algorithm = self.pairs['ALGORITHM']
            if self.pairs['DISPLAY'] == 'ascii':
                self.run_ascii(algorithm)
            if self.pairs['DISPLAY'] == 'mlx':
                display_mlx(self)


if __name__ == "__main__":
    try:
        MazeGenerator().choose_and_run()
    except Exception as e:
        print(e)
