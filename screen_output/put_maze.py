#!/usr/bin/env python3

from screen_output.window import Window
from time import sleep
from screen_output.image_data import ImgData

BLACK = 0x000000ff

NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


def first_gap(win: Window, x: int, y: int, direction: int) -> None:
    """
    It puts just the first gap of the path from the entry to the next block

    Args:
        win: Class with all the data of the program
        x: Screen coordinates where entry starts.
        y: Screen coordinates where entry starts.
        direction: The first direction the path will go to.
    """
    try:
        down = win.images.down_line.img
        up = win.images.up_line.img
        if win._show_path is False:
            down = win.images.clear_down_line.img
            up = win.images.clear_up_line.img
        if direction == 0:  # N
            for line in range(win._wall_thickness - 1, -1, -1):
                col = x + win._margin - win.half_wall
                win.mlx.mlx_put_image_to_window(
                    win.ptr, win.window, down,
                    col + win._wall_thickness,
                    y + win._margin + line
                )
            y -= win._block_size
        elif direction == 2:  # S
            for line in range(win._block_size - win._wall_thickness,
                              win._block_size, 1):
                col = x + win._margin - win.half_wall
                win.mlx.mlx_put_image_to_window(
                    win.ptr, win.window, down,
                    col + win._wall_thickness,
                    y + win._margin + win._wall_thickness + line
                )
            y += win._block_size
        elif direction == 1:  # E
            for col in range(win._block_size - win._wall_thickness,
                             win._block_size, 1):
                line = y + win._margin
                win.mlx.mlx_put_image_to_window(
                    win.ptr, win.window, up,
                    x + win._margin + win.half_wall + col,
                    line + win._wall_thickness
                )
            x += win._block_size
        elif direction == 3:  # W
            for col in range(win._wall_thickness - 1, -1, -1):
                line = y + win._margin
                win.mlx.mlx_put_image_to_window(
                    win.ptr, win.window, up,
                    x + win._margin - win.half_wall + col,
                    line + win._wall_thickness
                )
            x -= win._block_size
    except Exception as err:
        raise Exception(f"First path gap: {err}")


def fast_path(win: Window) -> None:
    """
    Show and hide the path putting rectangular blocks for each maze coordinate.

    Args:
        win: Class with all the data of the program
    """
    try:
        down = win.images.full_down.img
        up = win.images.full_up.img
        if win._show_path is False:
            down = win.images.clear_down.img
            up = win.images.clear_up.img
        win.mlx.mlx_sync(win.ptr, 3, win.window)
        y, x = win.gen.pairs["ENTRY"]
        moves = [(0, -1), (1, 0), (0, 1), (-1, 0)]
        path = win.gen.path
        if path is None or len(path) == 0:
            raise Exception("Path variable is empty!")
        first_gap(win, x * win._block_size, y * win._block_size, path[0])
        moves[path[0]]
        dx, dy = moves[path[0]]
        y += dy
        x += dx
        x *= win._block_size
        y *= win._block_size
        for letter in path[1:]:
            if letter == 0:  # N
                col = x + win._margin - win.half_wall
                win.mlx.mlx_put_image_to_window(
                    win.ptr, win.window, down,
                    col + win._wall_thickness,
                    y + win._margin
                )
                y -= win._block_size
            elif letter == 2:  # S
                col = x + win._margin - win.half_wall
                win.mlx.mlx_put_image_to_window(
                    win.ptr, win.window, down,
                    col + win._wall_thickness,
                    y + win._margin + win._wall_thickness
                )
                y += win._block_size
            elif letter == 1:  # E
                line = y + win._margin
                win.mlx.mlx_put_image_to_window(
                    win.ptr, win.window, up,
                    x + win._margin + win.half_wall,
                    line + win._wall_thickness
                )
                x += win._block_size
            elif letter == 3:  # W
                line = y + win._margin
                win.mlx.mlx_put_image_to_window(
                    win.ptr, win.window, up,
                    x + win._margin - win.half_wall,
                    line + win._wall_thickness
                )
                x -= win._block_size
    except Exception as err:
        raise Exception(f"fast_path: {err}")


def slow_path(win: Window) -> None:
    """
    Puts the path from Entry to Exit.
    Displaying line by line with a pause, to show it flowing.

    Args:
        win: Class with all the data of the program
    """
    try:
        win.mlx.mlx_sync(win.ptr, 3, win.window)
        y, x = win.gen.pairs["ENTRY"]
        moves = [(0, -1), (1, 0), (0, 1), (-1, 0)]
        path = win.gen.path
        if path is None or len(path) == 0:
            raise Exception("Path variable is empty!")
        first_gap(win, x * win._block_size, y * win._block_size, path[0])
        pause = 2 / len(path)
        moves[path[0]]
        dx, dy = moves[path[0]]
        y += dy
        x += dx
        x *= win._block_size
        y *= win._block_size
        for letter in path[1:]:
            if letter == 0:  # N
                for line in range(win._block_size - 1, -1, -1):
                    col = x + win._margin - win.half_wall
                    win.mlx.mlx_put_image_to_window(
                        win.ptr, win.window, win.images.down_line.img,
                        col + win._wall_thickness,
                        y + win._margin + line
                    )
                y -= win._block_size
            elif letter == 2:  # S
                for line in range(0, win._block_size, 1):
                    col = x + win._margin - win.half_wall
                    win.mlx.mlx_put_image_to_window(
                        win.ptr, win.window, win.images.down_line.img,
                        col + win._wall_thickness,
                        y + win._margin + win._wall_thickness + line
                    )
                y += win._block_size
            elif letter == 1:  # E
                for col in range(0, win._block_size, 1):
                    line = y + win._margin
                    win.mlx.mlx_put_image_to_window(
                        win.ptr, win.window, win.images.up_line.img,
                        x + win._margin + win.half_wall + col,
                        line + win._wall_thickness
                    )
                x += win._block_size
            elif letter == 3:  # W
                for col in range(win._block_size - 1, -1, -1):
                    line = y + win._margin
                    win.mlx.mlx_put_image_to_window(
                        win.ptr, win.window, win.images.up_line.img,
                        x + win._margin - win.half_wall + col,
                        line + win._wall_thickness
                    )
                x -= win._block_size
            sleep(pause)
    except Exception as err:
        raise Exception(f"slow_path: {err}")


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
        col * win._block_size + win._margin - win.half_wall,
        row * win._block_size + win._margin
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
        col * win._block_size + win._margin - win.half_wall,
        row * win._block_size + win._margin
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
        col * win._block_size + win._margin - win.half_wall,
        row * win._block_size + win._margin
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
        col * win._block_size + win._margin - win.half_wall,
        row * win._block_size + win._margin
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
        col * win._block_size + win._margin - win.half_wall,
        row * win._block_size + win._margin
    )


def put_maze(win: Window) -> None:
    """Put on the map coordinates all the contents, moving the walls half
    wall thickness to the side, compensating for the wal image being a wall
    thicker than the block.
    Output the maze to the maze.txt file
    """

    put_entry_exit(win)
    win.mlx.mlx_sync(win.ptr, 3, win.window)
    maze = win.gen.maze.maze
    row = 0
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


def put_entry_exit(win: Window) -> None:
    """
    Use the pairs data to put the entry and exit on the screen.

    Args:
        win: Class with all the data of the program.
    """

    try:
        entry_x = win.gen.pairs["ENTRY"][1] * win._block_size
        entry_y = win.gen.pairs["ENTRY"][0] * win._block_size + win._margin
        exit_x = win.gen.pairs["EXIT"][1] * win._block_size
        exit_y = win.gen.pairs["EXIT"][0] * win._block_size + win._margin
        win.mlx.mlx_sync(win.ptr, 3, win.window)
        win.mlx.mlx_put_image_to_window(
            win.ptr, win.window, win.images.entry.img,
            entry_x + win._margin - win.half_wall, entry_y
            )
        win.mlx.mlx_put_image_to_window(
            win.ptr, win.window, win.images.exit.img,
            exit_x + win._margin - win.half_wall, exit_y
            )
    except Exception as err:
        raise Exception(f"put_entry_exit: {err}")


def put_cell(win: Window, y: int, x: int, clear: bool = True) -> None:
    """
    If cell is on map puts the walls from the position y,x at screen.
    It clears the location with a black background before putting new walls.
    This is needed for the recursive algorithm as it overrites the same cell,
    but Wilson's only modify the location once, so it isn't needed.
    Then check the cells around that might have it's wall chipped to put too.

    Args:
        win: Class with all the data of the program.
        y: The line of the coordinate.
        x: The collum of the corrdinate.
        clear: Boolean telling to clear the cell locations before putting walls
    """

    def check_cells_around(win: Window, x: int, y: int) -> None:
        """
        Check the 4 cells on the edges around, accordingly to the walls that
        the current cell has, in order to fix a wall that might be chipped

        Args:
            win: Class with all the data of the program.
            y: The line of the coordinate.
            x: The collum of the corrdinate.
        """
        def is_on_map(win: Window, col: int, row: int) -> bool:
            """
            Checks if given coordinates are inside of the map.

            Args:
                win: Class with all the data of the program.
                y: The line of the coordinate.
                x: The collum of the corrdinate.

            Return: True if is on the map, False if not
            """
            if row < 0 or row >= win.gen.maze.height:
                return False
            if col < 0 or col >= win.gen.maze.width:
                return False
            return True

        try:
            win.mlx.mlx_sync(win.ptr, 3, win.window)
            cell = win.slow_maze[y][x]
            if cell ^ NORTH:
                if cell ^ WEST and is_on_map(win, x-1, y-1):  # Top left
                    check = win.slow_maze[y-1][x-1]
                    if check & EAST:
                        put_east(win, x-1, y-1)
                    elif check & SOUTH:
                        put_south(win, x-1, y-1)
                if cell ^ EAST and is_on_map(win, x+1, y-1):  # Top right
                    check = win.slow_maze[y-1][x+1]
                    if check & WEST:
                        put_west(win, x+1, y-1)
                    elif check & SOUTH:
                        put_south(win, x+1, y-1)
            if cell ^ SOUTH:
                if cell ^ WEST and is_on_map(win, x-1, y+1):  # Bottom left
                    check = win.slow_maze[y+1][x-1]
                    if check & EAST:
                        put_east(win, x-1, y+1)
                    elif check & NORTH:
                        put_north(win, x-1, y+1)
                if cell ^ EAST and is_on_map(win, x+1, y+1):  # Bottom right
                    check = win.slow_maze[y+1][x+1]
                    if check & WEST:
                        put_west(win, x+1, y+1)
                    elif check & NORTH:
                        put_north(win, x+1, y+1)
        except Exception as err:
            raise Exception(f"checking cells around {y, x}: {err}")

    try:
        clear_img = ImgData(
            win.mlx.mlx_new_image(win.ptr,
                                  win._block_size + win._wall_thickness,
                                  win._block_size + win._wall_thickness),
            win.mlx,
            win._block_size + win._wall_thickness,
            win._block_size + win._wall_thickness)
        clear_img.full_fill(BLACK, win)
    except Exception as err:
        print(f"Couldn't create clear image: {err}")
    if clear:
        try:
            win.mlx.mlx_put_image_to_window(
                win.ptr, win.window, clear_img.img,
                x * win._block_size + win._margin - win.half_wall,
                y * win._block_size + win._margin
            )
        except Exception as err:
            print(f"Error clearing cell: {err}")
    try:
        put_entry_exit(win)
        cell = win.slow_maze[y][x]
        if cell & NORTH:
            put_north(win, x, y)
        if cell & SOUTH:
            put_south(win, x, y)
        if cell & EAST:
            put_east(win, x, y)
        if cell & WEST:
            put_west(win, x, y)
        if clear:
            check_cells_around(win, x, y)
    except Exception as err:
        print(f"Error putting cell: {err}")
