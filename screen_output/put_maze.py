#!/usr/bin/env python3

from window import Window

NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


def put_maze(maze: list[list[int]], window: Window) -> None:
    """Put on the map coordinates the maze wall by wall"""

    def put_north(win: Window, col: int, row: int) -> None:
        """Put the north wall on the map coordinates"""
        win.mlx.mlx_put_image_to_window(
            win.ptr,
            win.window,
            win.walls.north.img,
            col * win._blocksize,
            row * win._blocksize
        )

    def put_south(win: Window, col: int, row: int) -> None:
        """Put the south wall on the map coordinates"""
        win.mlx.mlx_put_image_to_window(
            win.ptr,
            win.window,
            win.walls.south.img,
            col * win._blocksize,
            row * win._blocksize
        )

    def put_east(win: Window, col: int, row: int) -> None:
        """Put the east wall on the map coordinates"""
        win.mlx.mlx_put_image_to_window(
            win.ptr,
            win.window,
            win.walls.east.img,
            col * win._blocksize,
            row * win._blocksize
        )

    def put_west(win: Window, col: int, row: int) -> None:
        """Put the west wall on the map coordinates"""
        win.mlx.mlx_put_image_to_window(
            win.ptr,
            win.window,
            win.walls.west.img,
            col * win._blocksize,
            row * win._blocksize
        )

    row = 0
    for line in maze:
        col = 0
        for cell in line:
            if cell & NORTH:
                put_north(window, col, row)
            if cell & SOUTH:
                put_south(window, col, row)
            if cell & EAST:
                put_east(window, col, row)
            if cell & WEST:
                put_west(window, col, row)
            col += 1
        row += 1


def test() -> None:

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

    from window import key_handler
    maze = read_output_maze("output_maze.txt")
    win = Window(len(maze[0]), len(maze), "Test Window")
    print(maze)
    put_maze(maze, win)
    win.mlx.mlx_key_hook(win.window, key_handler, win)
    win.mlx.mlx_hook(win.window, 33, 0, win.close_window, None)
    win.mlx.mlx_loop(win.ptr)


if __name__ == "__main__":
    test()
