"""
This module handles the display of a maze on the scree and user commands.

Exposes the functions that will display the maze and wait for users outputs both as ASCII on a terminal or using Mlx module to display in a Window."""

#include here the ascii display
from .window import display_mlx

from ._version import __version__

__all__ = [
    "display_mlx"
]