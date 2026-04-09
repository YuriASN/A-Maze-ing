#!/usr/bin/env python3

from window import Window

NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8

def put_maze(maze: list[list[int]], win: Window) -> None:
    """Put on the map coordinates the maze wall by wall"""

    def put_north(win: Window, col: int, row: int) -> None:
        """Put the north wall on the map coordinates"""
        win.mlx.mlx_put_image_to_window(
            win.ptr,
            win.window,
            win.walls.north.img,
            col * win._block_size + (win._block_size // 2),
            row * win._block_size + (win._block_size // 2)
        )

    def put_south(win: Window, col: int, row: int) -> None:
        """Put the south wall on the map coordinates"""
        win.mlx.mlx_put_image_to_window(
            win.ptr,
            win.window,
            win.walls.south.img,
            col * win._block_size + (win._block_size // 2),
            row * win._block_size + (win._block_size // 2)
        )

    def put_east(win: Window, col: int, row: int) -> None:
        """Put the east wall on the map coordinates"""
        win.mlx.mlx_put_image_to_window(
            win.ptr,
            win.window,
            win.walls.east.img,
            col * win._block_size + (win._block_size // 2),
            row * win._block_size + (win._block_size // 2)
        )

    def put_west(win: Window, col: int, row: int) -> None:
        """Put the west wall on the map coordinates"""
        win.mlx.mlx_put_image_to_window(
            win.ptr,
            win.window,
            win.walls.west.img,
            col * win._block_size + (win._block_size // 2),
            row * win._block_size + (win._block_size // 2)
        )

    win.mlx.mlx_clear_window(win.ptr, win.window)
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
    win.put_key_info()


def test() -> None:
    from create_maze import Maze
    import read_input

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

    def key_handler(key_num: int, win: Window) -> None:
        """Handles the key press done on the program"""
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
            # call path_handler
        elif key_num == THREE or key_num == NUM_THREE:
            print(f"Changing maze colors with key: {key_num}")
            win.change_color()
            put_maze(maze, win)
        else:
            print(f"Key {key_num} has no action attributed")

    def read_output_maze(file) -> list[list[int]]:
        maze = []
        file = open(file)
        lines = file.readlines()
        file.close()
        hexa = '0123456789ABCDEF'
        i = 0
        for line in lines[0:-4]:
            maze.append([])
            for char in line[0:-1]:
                char = hexa.find(char)
                if char == -1:
                    print('ERROR')
                maze[i].append(char)
            i += 1
        return maze
    pairs = read_input.ReadConfig("config.txt").return_configs()
    print(pairs)
    if pairs is not None:
        maze_data = Maze(pairs['WIDTH'], pairs['HEIGHT'])
        maze_data.create_42()
    maze = maze_data.maze
    win = Window(len(maze[0]), len(maze), "Test Window", maze)
    win.put_key_info()
    put_maze(maze, win)
    win.mlx.mlx_key_hook(win.window, key_handler, win)
    win.mlx.mlx_hook(win.window, 33, 0, win.close_window, None)
    win.mlx.mlx_loop(win.ptr)


if __name__ == "__main__":
    test()
