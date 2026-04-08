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

# Key codes
ESC = 65307
ONE = 49
NUM_ONE = 65436
TWO = 50
NUM_TWO = 65433
THREE = 51
NUM_THREE = 65435
FOUR = 52
NUM_FOUR = 65430
RED = 255

# Coordinates for walls
NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


class Window():

    def __init__(self, width: int, height: int, name: str,
                 block_size: int = 32) -> None:
        """Starts the window of the maze with the
        height and width multipied by 32.
        And saves the current color to use.
        The block size is by default 32x32."""
        # Need to get screen size and work with it ??
        self._name = name
        self._blocksize = block_size
        self._width = width * self._blocksize
        self._height = height * self._blocksize
        self._color = WHITE
        self._show_path = False
        self.mlx = Mlx()
        self.ptr = self.mlx.mlx_init()
        self.window = self.mlx.mlx_new_window(
            self.ptr,
            self._width,
            self._height,
            self._name
        )
        self.mlx.mlx_clear_window(self.ptr, self.window)
        self.walls = Walls(self._blocksize, self._color, self)

    def close_window(self, mule: any) -> None:
        """Properly close the window avoiding memory leaks.
        Argument mule is needed for mlx hook"""
        self.walls.destroy(self)
        self.mlx.mlx_destroy_window(self.ptr, self.window)
        self.mlx.mlx_loop_exit(self.ptr)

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


def key_handler(key_num: int, win: Window) -> None:
    if key_num == ESC or key_num == FOUR or key_num == NUM_FOUR:
        print(f"Quiting in key_handler with key: {key_num}")  # debugg
        win.close_window(None)
    elif key_num == ONE or key_num == NUM_ONE:
        print(f"Generating new maze with key: {key_num}")  # debugg
    elif key_num == TWO or key_num == NUM_TWO:
        if win._show_path is True:
            print(f"Hiding path with key: {key_num}")  # debugg
        else:
            print(f"Showing path with key: {key_num}")  # debugg
        win.path()
    elif key_num == THREE or key_num == NUM_THREE:
        print(f"Changing maze colors with key: {key_num}")
        win.change_color()
    else:
        print(f"Key {key_num} has no action attributed")
