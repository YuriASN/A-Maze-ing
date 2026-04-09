#!/usr/bin/env python3

from window import Window

NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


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

    maze = win.maze_data.maze
    win.mlx.mlx_clear_window(win.ptr, win.window)
    win.put_key_info()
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


def test() -> None:
    from create_maze import Maze
    import read_input

    pairs = read_input.ReadConfig("config.txt").return_configs()
    print(pairs)
    if pairs is not None:
        maze_data = Maze(pairs['WIDTH'], pairs['HEIGHT'], pairs)
        maze_data.create_42()
    win = Window("Test Window", maze_data)
    win.put_key_info()
    put_maze(win)
    # win.mlx.mlx_pixel_put(win.ptr, win.window, 10, 10, 0x000080ff)
    win.mlx.mlx_key_hook(win.window, win.key_handler, None)
    win.mlx.mlx_hook(win.window, 33, 0, win.close_window, None)
    win.mlx.mlx_loop(win.ptr)


if __name__ == "__main__":
    test()
