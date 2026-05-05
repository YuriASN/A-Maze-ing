"""Main module for the A-Maze-ing maze generator application.

This module orchestrates the entire maze generation process, including
configuration reading, maze creation, path finding, and display. It provides
a command-line interface for interactive maze generation and exploration.

Modules imported:
    - MazeGenerator: Main controller class for maze generation.
    - display_ascii: Function for display the maze in ascii format.
    - display_mlx: Function for display the maze in mlx format.
"""

from mazegen import MazeGenerator
from screen_output import display_ascii, display_mlx
import sys


def maze() -> None:
    if len(sys.argv) != 2:
        print("Please input a valid format: "
              + "python3 a_maze_ing.py config_file")
        return
    generator = MazeGenerator()
    if generator.check_pairs(sys.argv[1]):
        if generator.pairs['DISPLAY'] == 'ascii':
            display_ascii(generator)
        if generator.pairs['DISPLAY'] == 'mlx':
            display_mlx(generator)


if __name__ == "__main__":
    try:
        maze()
    except Exception as e:
        print(e)
