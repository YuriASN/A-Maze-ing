#!/usr/bin/env python3

from create_maze import Maze
from mlx import Mlx
from walls import Walls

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

# Colors R, G, B, A
LIME: int = 0x00ff00ff
RED: int = 0xff0000ff
BLUE: int = 0x0000ffff
YELLOW: int = 0xffff00ff
WHITE: int = 0xffffffff
TRASNPARENT: int = 0x00000000

# Coordinates for walls
NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


class Window():

    def __init__(self, name: str, maze: Maze, block_size: int = 32) -> None:
        """Starts the window of the program, having all the data needed"""

        self.mlx = Mlx()
        self._name = name
        self.maze_data = maze
        # get screen size and calculates the best block_size in case the window is too big for the screen
        self._block_size = block_size
        self._margin = self._block_size // 2
        self._wall_thickness = self._block_size // 6
        self._width = (maze.width + 1) * self._block_size
        self._height = (maze.height + 2) * self._block_size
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
        self.walls = Walls(self._block_size + self._wall_thickness,
                           self._color, self)

    def put_key_info(self) -> None:
        """Put the buttons info on the bottom of the screen"""
        self.mlx.mlx_string_put(self.ptr, self.window,
                                self._margin,
                                self._height - self._block_size,
                                WHITE,
                                "1: Regen; 2: Path; 3: Color; 4: Quit")

    def put_values(self, x: int, y: int, color: int) -> None:
        """
        Put values inside of the walls. As entry, exit and path

        Args:
            x: Collum coordinate on the maze to put the value
            y: Line coordinate on the maze to put the value

        Returns:
            None
        """

        for row in range(self._wall_thickness, self._block_size):
            for col in range(self._wall_thickness, self._block_size):
                self.mlx.mlx_pixel_put(
                    self.ptr,
                    self.window,
                    col + (x * self._block_size) + self._margin,
                    row + (y * self._block_size) + self._margin,
                    color
                )

    def put_entry_exit(self) -> None:
        """Use the maze_data to put the entry and exit on the screen"""

        entry = self.maze_data.entry
        exit = self.maze_data.exit
        self.put_values(entry[0], entry[1], WHITE)
        self.put_values(exit[0], exit[1], WHITE)

    def path_handler(self) -> None:
        """Shows/Hide the path from entry to exit"""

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
        self.walls.color_update(self._color, self)
        # update screen put_maze()

    def key_handler(self, key_num: int, mule: any) -> None:
        """Handles the key press done on the program"""

        from put_maze import put_maze
        if key_num == ESC or key_num == FOUR or key_num == NUM_FOUR:
            print(f"Quiting in key_handler with key: {key_num}")  # debugg
            self.close_window(None)
        elif key_num == ONE or key_num == NUM_ONE:
            print(f"Generating new maze with key: {key_num}")  # debugg
        elif key_num == TWO or key_num == NUM_TWO:
            if self._show_path is True:
                print(f"Hiding path with key: {key_num}")  # debugg
            else:
                print(f"Showing path with key: {key_num}")  # debugg
            self.path()
            # call path_handler
        elif key_num == THREE or key_num == NUM_THREE:
            print(f"Changing maze colors with key: {key_num}")
            self.change_color()
            put_maze(self)
        else:
            print(f"Key {key_num} has no action attributed")
