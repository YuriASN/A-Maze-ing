#!/usr/bin/env python3

from mlx import Mlx
from walls import Walls

# Colors R, G, B, A
LIME = 0x00ff00ff
RED = 0xff0000ff
BLUE = 0x000080ff
YELLOW = 0xffff00ff
WHITE = 0xffffffff
TRASNPARENT = 0x00000000ff

# Coordinates for walls
NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


class Window():

    def __init__(self, width: int, height: int, name: str,
                 maze: list[list[int]], block_size: int = 32) -> None:
        """Starts the window of the maze with the
        height and width multipied by 32.
        And saves the current color to use.
        The block size is by default 32x32."""
        # Need to get screen size and work with it ??
        self.mlx = Mlx()
        self._name = name
        # get screen size and calculates the best block_size in case the window is too big for the screen
        self._block_size = block_size
        self._width = (width + 1) * self._block_size
        self._height = (height + 2) * self._block_size
        self._color = WHITE
        self._show_path = False
        self.ptr = self.mlx.mlx_init()
        self.window = self.mlx.mlx_new_window(
            self.ptr,
            self._width,
            self._height,
            self._name
        )
        self.mlx.mlx_clear_window(self.ptr, self.window)
        self.walls = Walls(self._block_size, self._color, self)
        self.maze = maze  # Might change that to keep on the main class

    def put_key_info(self) -> None:
        self.mlx.mlx_string_put(self.ptr, self.window,
                                self._block_size // 6,
                                self._height - self._block_size,
                                WHITE,
                                "1: Regen; 2: Path; 3: Color; 4: Quit")

    def close_window(self, mule: any) -> None:
        """Properly close the window avoiding memory leaks.
        Argument mule is needed for mlx hook"""
        self.walls.destroy(self)
        self.mlx.mlx_destroy_window(self.ptr, self.window)
        self.mlx.mlx_release(self.ptr)

    def path(self) -> None:
        if self._show_path is True:
            self._show_path = False
        else:
            self._show_path = True

    def change_color(self) -> None:
        if self._color == LIME:
            self._color = WHITE
        else:
            self._color = LIME
        self.walls.color_update(self._color)
        # update screen put_maze()
