#!/usr/bin/env python3

from mlx import Mlx


class Window():
    def __init__(self, width: int, height: int, color: int) -> None:
        """Starts the window of the maze with the
        height and width multipied by 32.
        And saves the current color to use."""

        self._width = width * 32
        self._height = height * 32
        self.color = color
        self.mlx = Mlx()
        self.init = self.mlx.mlx_init()
        self.window = self.mlx.mlx_new_window(
            self.init,
            self._width,
            self._height,
            "A-Maze-ing"
        )

    def close_window(self) -> None:
        self.mlx.mlx_destroy_window(self.init, self.window)
