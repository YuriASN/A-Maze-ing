#!/usr/bin/env python3

from window import Window
from valid_output import OutputFile
from time import sleep

NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


def hide_path(win: Window) -> None:
    """
    Hide the path putting black blocks for each maze coordinate.

    Args:
        win: Class with all the data of the program
    """

    y, x = win.prog.pairs["ENTRY"]
    moves = [(0, -1), (1, 0), (0, 1), (-1, 0)]
    path = win.prog.path
    if path is None or len(path) == 0:
        raise Exception("Path variable is empty!")
    moves[path[0]]
    dx, dy = moves[path[0]]
    y += dy
    x += dx
    x *= win._block_size
    y *= win._block_size
    # Makes sure that image is put before put another
    win.mlx.mlx_sync(win.ptr, 3, win.window)
    for letter in path[1:]:
        if letter == 0:  # N
            col = x + win._margin - win.half_wall
            win.mlx.mlx_put_image_to_window(
                win.ptr, win.window, win.images.clear_down.img,
                col + win._wall_thickness,
                y + win._margin
            )
            y -= win._block_size
        elif letter == 2:  # S
            col = x + win._margin - win.half_wall
            win.mlx.mlx_put_image_to_window(
                win.ptr, win.window, win.images.clear_down.img,
                col + win._wall_thickness,
                y + win._margin + win._wall_thickness
            )
            y += win._block_size
        elif letter == 1:  # E
            line = y + win._margin
            win.mlx.mlx_put_image_to_window(
                win.ptr, win.window, win.images.clear_up.img,
                x + win._margin + win.half_wall,
                line + win._wall_thickness
            )
            x += win._block_size
        elif letter == 3:  # W
            line = y + win._margin
            win.mlx.mlx_put_image_to_window(
                win.ptr, win.window, win.images.clear_up.img,
                x + win._margin - win.half_wall,
                line + win._wall_thickness
            )
            x -= win._block_size


def show_path(win: Window) -> None:
    """
    Puts or removes the path from Entry to Exit.
    Displaying line by line with a pause, to show it expanding.

    Args:
        win: Class with all the data of the program
    """

    y, x = win.prog.pairs["ENTRY"]
    moves = [(0, -1), (1, 0), (0, 1), (-1, 0)]
    jump = 1
    path = win.prog.path
    if path is None or len(path) == 0:
        raise Exception("Path variable is empty!")
    pause = 2 / len(path)
    moves[path[0]]
    dx, dy = moves[path[0]]
    y += dy
    x += dx
    x *= win._block_size
    y *= win._block_size
    for letter in path[1:]:
        if letter == 0:  # N
            for line in range(win._block_size - 1, -1, -jump):
                col = x + win._margin - win.half_wall
                win.mlx.mlx_put_image_to_window(
                    win.ptr, win.window, win.images.down_line.img,
                    col + win._wall_thickness,
                    y + win._margin + line
                )
            y -= win._block_size
        elif letter == 2:  # S
            for line in range(0, win._block_size, jump):
                col = x + win._margin - win.half_wall
                win.mlx.mlx_put_image_to_window(
                    win.ptr, win.window, win.images.down_line.img,
                    col + win._wall_thickness,
                    y + win._margin + win._wall_thickness + line
                )
            y += win._block_size
        elif letter == 1:  # E
            for col in range(0, win._block_size, jump):
                line = y + win._margin
                win.mlx.mlx_put_image_to_window(
                    win.ptr, win.window, win.images.up_line.img,
                    x + win._margin + (win.half_wall) + col,
                    line + win._wall_thickness
                )
            x += win._block_size
        elif letter == 3:  # W
            for col in range(win._block_size - 1, -1, -jump):
                line = y + win._margin
                win.mlx.mlx_put_image_to_window(
                    win.ptr, win.window, win.images.up_line.img,
                    x + win._margin - (win.half_wall) + col,
                    line + win._wall_thickness
                )
            x -= win._block_size
        # Makes sure that image is put before put another
        win.mlx.mlx_sync(win.ptr, 3, win.window)
        sleep(pause)


def put_maze(win: Window) -> None:
    """Put on the map coordinates all the contents, moving the walls half
    wall thickness to the side, compensating for the wal image being a wall
    thicker than the block.
    Output the maze to the maze.txt file
    """

    def put_north(win: Window, col: int, row: int) -> None:
        """
        Put the north wall on the map coordinates.

        Args:
            win: Class with all the data from the program.
            col: Maze collum to put the wall.
            row: Maze row to put the wall.
        """

        win.mlx.mlx_put_image_to_window(
            win.ptr,
            win.window,
            win.walls.north.img,
            col * win._block_size + (win._margin) - (win.half_wall),
            row * win._block_size + (win._margin)
        )

    def put_south(win: Window, col: int, row: int) -> None:
        """
        Put the south wall on the map coordinates.

        Args:
            win: Class with all the data from the program.
            col: Maze collum to put the wall.
            row: Maze row to put the wall.
        """

        win.mlx.mlx_put_image_to_window(
            win.ptr,
            win.window,
            win.walls.south.img,
            col * win._block_size + (win._margin) - (win.half_wall),
            row * win._block_size + (win._margin)
        )

    def put_east(win: Window, col: int, row: int) -> None:
        """
        Put the east wall on the map coordinates.

        Args:
            win: Class with all the data from the program.
            col: Maze collum to put the wall.
            row: Maze row to put the wall.
        """

        win.mlx.mlx_put_image_to_window(
            win.ptr,
            win.window,
            win.walls.east.img,
            col * win._block_size + (win._margin) - (win.half_wall),
            row * win._block_size + (win._margin)
        )

    def put_west(win: Window, col: int, row: int) -> None:
        """
        Put the west wall on the map coordinates.

        Args:
            win: Class with all the data from the program.
            col: Maze collum to put the wall.
            row: Maze row to put the wall.
        """

        win.mlx.mlx_put_image_to_window(
            win.ptr,
            win.window,
            win.walls.west.img,
            col * win._block_size + (win._margin) - (win.half_wall),
            row * win._block_size + (win._margin)
        )

    def put_42_cell(win: Window, col: int, row: int) -> None:
        """
        Put the 42 display cell's in white

        Args:
            win: Class with all the data from the program.
            col: Maze collum to fill the center.
            row: Maze row to fill the center.
        """

        win.mlx.mlx_put_image_to_window(
            win.ptr,
            win.window,
            win.images.school.img,
            col * win._block_size + (win._margin) - (win.half_wall),
            row * win._block_size + (win._margin)
        )

    maze = win.prog.maze.maze
    row = 0
    # Makes sure that image is put before put another
    win.mlx.mlx_sync(win.ptr, 3, win.window)
    for line in maze:
        col = 0
        for cell in line:
            if cell & NORTH and cell & SOUTH and cell & WEST and cell & EAST:
                put_42_cell(win, col, row)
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
    put_entry_exit(win)
    output = OutputFile(win.prog.pairs)
    output.open_and_write(maze, win.prog.path_str)


def put_entry_exit(win: Window) -> None:
    """
    Use the pairs data to put the entry and exit on the screen.

    Args:
        win: Class with all the data of the program.
    """

    entry_x = win.prog.pairs["ENTRY"][1] * win._block_size
    entry_y = win.prog.pairs["ENTRY"][0] * win._block_size + win._margin
    exit_x = win.prog.pairs["EXIT"][1] * win._block_size
    exit_y = win.prog.pairs["EXIT"][0] * win._block_size + win._margin
    win.mlx.mlx_put_image_to_window(
        win.ptr, win.window, win.images.entry.img,
        entry_x + win._margin - win.half_wall, entry_y
        )
    win.mlx.mlx_put_image_to_window(
        win.ptr, win.window, win.images.exit.img,
        exit_x + win._margin - win.half_wall, exit_y
        )
