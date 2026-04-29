"""Main module for the A-Maze-ing maze generator application.

This module orchestrates the entire maze generation process, including
configuration reading, maze creation, path finding, and display. It provides
a command-line interface for interactive maze generation and exploration.

Modules imported:
    - ReadConfig: Configuration file parsing and validation
    - Display: ASCII maze visualization
    - Maze: Maze data structure initialization
    - AlgorithmWilson: Wilson's maze generation algorithm
    - AlgorithmRecursive: Recursive backtracking maze generation algorithm
    - OutputFile: File output for maze data
"""

from read_config import MazeGenerator
from screen_output import run_ascii, display_mlx
import sys


def funcao() -> None:
    if len(sys.argv) != 2:
        print("Please input a valid format: "
              + "python3 a_maze_ing.py config_file")
        return
    m = MazeGenerator()
    if m.check_pairs(sys.argv[1]):
        if m.pairs['DISPLAY'] == 'ascii':
            run_ascii(m)
        if m.pairs['DISPLAY'] == 'mlx':
            display_mlx(m)


if __name__ == "__main__":
    try:
        funcao()
    except Exception as e:
        print(e)
