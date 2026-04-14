#!/usr/bin/env python3

from window import Window
from time import sleep

NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


def put_slow_path(win: Window) -> None:
    """
    Puts the path from Entry to Exit displaying line by line with a pause.

    Args:
        win: Class with all the data of the program

    Return:
        None
    """
    pass
    x, y = win.prog.pairs["ENTRY"]
    x *= win._block_size
    y *= win._block_size
    pause = 0.1
    path = win.maze_data.path
    for letter in path:
        if letter == "N":
            for line in range(win._block_size, -1, -1):
                col = x + win._margin
                win.mlx.mlx_put_image_to_window(
                    win.ptr, win.window, win.images.down_line,
                    col, y + win._margin - win._wall_thickness + line
                )
        elif letter == "S":
            for line in range(win._block_size):
                col = x + win._margin
                win.mlx.mlx_put_image_to_window(
                    win.ptr, win.window, win.images.down_line,
                    col, y + win._margin + win._wall_thickness + line
                )
        elif letter == "E":
            for col in range(win._block_size):
                line = y + win._margin
                win.mlx.mlx_put_image_to_window(
                    win.ptr, win.window, win.images.up_line,
                    x + win._margin + win._wall_thickness + col, line
                )
        elif letter == "W":
            for col in range(win._block_size, -1, -1):
                line = y + win._margin
                win.mlx.mlx_put_image_to_window(
                    win.ptr, win.window, win.images.up_line,
                    x + win._margin - win._wall_thickness + col, line
                )
        sleep(pause)


def put_maze(win: Window) -> None:
    """Put on the map coordinates all the contents, moving the walls half
    wall thickness to the side, compensating for the wal image being a wall
    thicker than the block"""

    def put_north(win: Window, col: int, row: int) -> None:
        """Put the north wall on the map coordinates."""
        win.mlx.mlx_put_image_to_window(
            win.ptr,
            win.window,
            win.walls.north.img,
            col * win._block_size + (win._margin) - (win._wall_thickness // 2),
            row * win._block_size + (win._margin)
        )

    def put_south(win: Window, col: int, row: int) -> None:
        """Put the south wall on the map coordinates."""
        win.mlx.mlx_put_image_to_window(
            win.ptr,
            win.window,
            win.walls.south.img,
            col * win._block_size + (win._margin) - (win._wall_thickness // 2),
            row * win._block_size + (win._margin)
        )

    def put_east(win: Window, col: int, row: int) -> None:
        """Put the east wall on the map coordinates."""
        win.mlx.mlx_put_image_to_window(
            win.ptr,
            win.window,
            win.walls.east.img,
            col * win._block_size + (win._margin) - (win._wall_thickness // 2),
            row * win._block_size + (win._margin)
        )

    def put_west(win: Window, col: int, row: int) -> None:
        """Put the west wall on the map coordinates."""
        win.mlx.mlx_put_image_to_window(
            win.ptr,
            win.window,
            win.walls.west.img,
            col * win._block_size + (win._margin) - (win._wall_thickness // 2),
            row * win._block_size + (win._margin)
        )

    maze = win.program.maze.maze
    row = 0
    for line in maze:
        col = 0
        for cell in line:
            if cell & NORTH:
                put_north(win, col, row)
            if cell & SOUTH:
                put_south(win, col, row)
            if cell & EAST:
                put_east(win, col, row)
            if cell & WEST:
                put_west(win, col, row)
            col += 1
        row += 1
    win.put_entry_exit()
