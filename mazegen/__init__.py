"""
Module that parses, creates and output the maze in hex.

This exposes the classes that:
    Read and parse the configuration file
    Create the maze using those values and the wanted algorithm
    Output the maze as a hex digit per cell
"""

# Explanation: Import functions that can be used by the user.
# Each file of the module has to import from the file needed
# so that those functions aren't here.
from .mazegen import MazeGenerator

from ._version import __version__ as module_version

__version__ = module_version

__all__ = ["MazeGenerator"]
