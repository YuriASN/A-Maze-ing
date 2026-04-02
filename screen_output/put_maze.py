#!/usr/bin/env python3

from .window import Window


NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


def put_maze(maze: list[list[int]], window: Window) -> None:
    """Put on the map coordinates the maze wall by wall"""

    def put_west(window: Window, x: int, y: int) -> None:
        """Put the west wall (8x32) on the map coordinates"""

        for i in range(24, 32):
            for j in range(32):
                window.mlx.mlx_pixel_put(
                    window.init,
                    window.window,
                    (x * 32) + i,
                    (y * 32) + j,
                    window.color
                    )

    def put_east(window: Window, x: int, y: int) -> None:
        """Put the east wall (8x32) on the map coordinates"""

        for i in range(8):
            for j in range(32):
                window.mlx.mlx_pixel_put(
                    window.init,
                    window.window,
                    (x * 32) + i,
                    (y * 32) + j,
                    window.color
                    )

    def put_south(window: Window, x: int, y: int) -> None:
        """Put the south wall (32x8) on the map coordinates"""

        for i in range(32):
            for j in range(24, 32):
                window.mlx.mlx_pixel_put(
                    window.init,
                    window.window,
                    (x * 32) + i,
                    (y * 32) + j,
                    window.color
                    )

    def put_north(window: Window, x: int, y: int) -> None:
        """Put the north wall (32x8) on the map coordinates"""

        for i in range(32):
            for j in range(8):
                window.mlx.mlx_pixel_put(
                    window.init,
                    window.window,
                    (x * 32) + i,
                    (y * 32) + j,
                    window.color
                    )

    x = 0
    for line in maze:
        y = 0
        for cell in line:
            if cell & NORTH:
                put_north(window, x, y)
            if cell & SOUTH:
                put_south(window, x, y)
            if cell & EAST:
                put_east(window, x, y)
            if cell & WEST:
                put_west(window, x, y)
            y += 1
        x += 1
