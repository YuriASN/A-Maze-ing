#!/usr/bin/env python3
from a_maze_ing import MazeGenerator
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


def best_window_size(screen_x: int, screen_y: int,
                     maze_x: int, maze_y: int) -> int:
    """Chooses the bigger size for the block size that can fit in the window,
    returning it's value"""
    for size in range(36, 0, -6):
        if (maze_x + 1) * size > screen_x or (maze_y + 2) * size > screen_y:
            continue
        else:
            return size
    if (maze_x + 1) * 6 > screen_x:
        raise Exception(f"Width of {maze_x} is too wide for this screen")
    else:
        raise Exception(f"Height of {maze_y} is too high for this screen")


class Window():

    def __init__(self, name: str, program: MazeGenerator,
                 block_size: int = 36) -> None:
        """Starts the window of the program, having all the data needed"""

        self.prog = program
        self._name = name
        self._block_size = block_size
        try:
            maze_width = program.pairs["WIDTH"]
            maze_height = program.pairs["HEIGHT"]
        except KeyError as err:
            print(f"Initializing error on pairs: {err}")
        self._margin = self._block_size // 2
        self._wall_thickness = self._block_size // 6
        self._color = WHITE
        self._show_path = False
        try:
            self.mlx = Mlx()
            self.ptr = self.mlx.mlx_init()
            mule, screen_x, screen_y = self.mlx.mlx_get_screen_size(self.ptr)
            self._width = (maze_width + 1) * self._block_size
            self._height = (maze_height + 2) * self._block_size
            print(screen_x, screen_y)#
            print(self._width, self._height)#
            try:
                if self._width > screen_x or self._height > screen_y:
                    self._block_size = best_window_size(screen_x,
                                                        screen_y,
                                                        maze_width,
                                                        maze_height)
                    self._width = (maze_width + 1) * self._block_size
                    self._height = (maze_height + 2) * self._block_size
                print(self._width, self._height)#
            except Exception as err:
                raise err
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
        except Exception as err:
            print(f"Initializing window: {err}")

    def put_key_info(self) -> None:
        """Put the buttons info on the bottom of the screen"""
        try:
            self.mlx.mlx_string_put(self.ptr, self.window,
                                    self._margin,
                                    self._height - self._block_size,
                                    WHITE,
                                    "1: Regen; 2: Path; 3: Color; 4: Quit")
        except Exception as err:
            raise f"Putting key_info: {err}"

    def path_handler(self) -> None:
        """
        Handles the show/hide path command
        """

        from put_maze import put_maze, put_slow_path  #   fix this import
        try:
            if self._show_path is True:
                self._show_path = False
                self.mlx.mlx_clear_window(self.ptr, self.window)
                self.put_key_info()
                put_maze(self)
            else:
                self._show_path = True
                put_slow_path(self)
        except Exception as err:
            raise err

    def close_window(self, mule: any) -> None:
        """Properly close the window avoiding memory leaks.
        Argument mule is needed for mlx hook"""

        try:
            self.walls.destroy(self)
            self.images.destroy(self)
            self.mlx.mlx_destroy_window(self.ptr, self.window)
            self.mlx.mlx_release(self.ptr)
        except Exception as err:
            print(f"Closing window: {err}")

    def change_color(self) -> None:
        """Change de color of the walls"""

        if self._color == LIME:
            self._color = WHITE
        else:
            self._color = LIME
        try:
            self.walls.color_update(self._color, self)
        except Exception as err:
            raise err

    def key_handler(self, key_num: int, mule: any) -> None:
        """Handles the key press done on the program"""

        from put_maze import put_maze  #how to import without cycle
        if key_num == ONE or key_num == NUM_ONE:
            print(f"Generating new maze with key: {key_num}")  # debugg
            try:
                self.prog.empty_maze()
                if self.prog.pairs["ALGORITHM"] == 'both':
                    self.prog.prim_algorithm()
                self.prog.recursive_algorithm()
                self._show_path = False
                self.mlx.mlx_clear_window(self.ptr, self.window)
                put_maze(self)
                self.put_key_info()
            except Exception as err:
                print(f"Generating new maze: {err}")
        elif key_num == TWO or key_num == NUM_TWO:
            if self._show_path is True:  # debbug
                print(f"Hiding path with key: {key_num}")  # debugg
            else:  # debbug
                print(f"Showing path with key: {key_num}")  # debugg
            try:
                self.path_handler()
            except Exception as err:
                print(f"Error trying to show/hide path: {err}")
        elif key_num == THREE or key_num == NUM_THREE:
            print(f"Changing maze colors with key: {key_num}")  # debugg
            try:
                self.change_color()
                put_maze(self)
            except Exception as err:
                print(f"Changing wall's colors: {err}")
        elif key_num == ESC or key_num == FOUR or key_num == NUM_FOUR:
            print(f"Quiting in key_handler with key: {key_num}")  # debugg
            self.close_window(None)
        else:  # debuug
            print(f"Key {key_num} has no action attributed")  # debugg


def display_mlx(program: MazeGenerator) -> None:
    """
    Display the program on a window using the mlx functions
    """

    from put_maze import put_maze  #how to import without cycle
    try:
        print("Creating first maze. Please wait...")
        program.empty_maze()
        if program.pairs["ALGORITHM"] == 'both':
            program.prim_algorithm()
        program.recursive_algorithm()
    except Exception as err:
        print(f"Error creating first maze: {err}")
        exit()
    try:
        print("Opening the window...")
        win = Window("A-Maze-ing", program)
        win.mlx.mlx_clear_window(win.ptr, win.window)
        win.put_key_info()
        put_maze(win)
    except Exception as err:
        print(f"Error displaying first maze: {err}")
        exit()
    win.mlx.mlx_key_hook(win.window, win.key_handler, None)
    win.mlx.mlx_hook(win.window, 33, 0, win.close_window, None)
    win.mlx.mlx_loop(win.ptr)
