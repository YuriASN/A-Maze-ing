#!/usr/bin/env python3
from ..read_config_final.a_maze_ing import Initialize
from ..read_config_final.create_maze import Maze
from mlx import Mlx
from walls import Walls
from images_creation import Images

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
WHITE: int = 0xffffffff
TRANSPARENT: int = 0x00000000

# Coordinates for walls
NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


class Window():

    def __init__(self, name: str, program: Initialize,
                 block_size: int = 32) -> None:
        """Starts the window of the program, having all the data needed"""

        self.prog = program
        self.mlx = Mlx()
        self._name = name
        program.empty_maze()
        # get screen size and calculates the best block_size in case the window is too big for the screen.
        # check_block_size(block_size) has to be positive, and multiple of 4. If not, already fixes it
        self._block_size = block_size
        self._margin = self._block_size // 2
        self._wall_thickness = self._block_size // 6
        self._width = (program.maze.width + 1) * self._block_size
        self._height = (program.maze.height + 2) * self._block_size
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
        self.images = Images(self, self._block_size + self._wall_thickness,
                             self._wall_thickness)

    def put_key_info(self) -> None:
        """Put the buttons info on the bottom of the screen"""
        self.mlx.mlx_string_put(self.ptr, self.window,
                                self._margin,
                                self._height - self._block_size,
                                WHITE,
                                "1: Regen; 2: Path; 3: Color; 4: Quit")

    def put_entry_exit(self) -> None:
        """Use the pairs data to put the entry and exit on the screen"""

        entry_x = self.prog.pairs["ENTRY"][0] * self._block_size + self._margin
        entry_y = self.prog.pairs["ENTRY"][1] * self._block_size + self._margin
        exit_x = self.prog.pairs["EXIT"][0] * self._block_size + self._margin
        exit_y = self.prog.pairs["EXIT"][1] * self._block_size + self._margin
        self.mlx.mlx_put_image_to_window(self.ptr, self.window,
                                         self.images.entry.img,
                                         entry_x, entry_y)
        self.mlx.mlx_put_image_to_window(self.ptr, self.window,
                                         self.images.exit.img,
                                         exit_x, exit_y)

    def path_handler(self) -> None:
        """
        Handles the show/hide path command
        """

        from put_maze import put_maze, put_slow_path  #fix this import
        if self._show_path is True:
            self._show_path = False
            self.mlx.mlx_clear_window(self.ptr, self.window)
            put_maze(self)
        else:
            self._show_path = True
            put_slow_path(self)

    def close_window(self, mule: any) -> None:
        """Properly close the window avoiding memory leaks.
        Argument mule is needed for mlx hook"""

        self.walls.destroy(self)
        self.mlx.mlx_destroy_window(self.ptr, self.window)
        self.mlx.mlx_release(self.ptr)

    def change_color(self) -> None:
        """Change de color of the walls"""

        if self._color == LIME:
            self._color = WHITE
        else:
            self._color = LIME
        self.walls.color_update(self._color, self)
        from put_maze import put_maze  #how to import without cycle
        put_maze(self)

    def key_handler(self, key_num: int, mule: any) -> None:
        """Handles the key press done on the program"""

        from put_maze import put_maze  #how to import without cycle
        if key_num == ONE or key_num == NUM_ONE:
            print(f"Generating new maze with key: {key_num}")  # debugg
            self.mlx.mlx_clear_window(self.ptr, self.window)
            self._show_path = False
            self.put_key_info()
            put_maze(self)
        elif key_num == TWO or key_num == NUM_TWO:
            if self._show_path is True:
                print(f"Hiding path with key: {key_num}")  # debugg
            else:
                print(f"Showing path with key: {key_num}")  # debugg
            self.path_handler()
        elif key_num == THREE or key_num == NUM_THREE:
            print(f"Changing maze colors with key: {key_num}")  # debugg
            self.change_color()
            put_maze(self)
        elif key_num == ESC or key_num == FOUR or key_num == NUM_FOUR:
            print(f"Quiting in key_handler with key: {key_num}")  # debugg
            self.close_window(None)
        else:
            print(f"Key {key_num} has no action attributed")  # debugg


def display_mlx(program: Initialize) -> None:
    """
    Display the program on a window using the mlx functions
    """

    from put_maze import put_maze  #how to import without cycle
    win = Window("A-Maze-ing", program)
    win.mlx.mlx_clear_window(win.ptr, win.window)
    win.put_key_info()
    put_maze(win)
    win.mlx.mlx_key_hook(win.window, win.key_handler, None)
    win.mlx.mlx_hook(win.window, 33, 0, win.close_window, None)
    win.mlx.mlx_loop(win.ptr)
