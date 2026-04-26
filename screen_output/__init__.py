"""
This module handles the display of a maze on the screen and user commands.

Exposes the functions that will display the maze and wait for users outputs
both as ASCII on a terminal or using Mlx module to display in a Window."""

from .print_ascii import DisplayAscii
from .window import display_mlx
from .put_maze import put_cell

from ._version import __version__

__all__ = [
    "display_mlx",
    "put_cell",
    "DisplayAscii"
]
