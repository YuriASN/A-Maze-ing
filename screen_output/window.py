#!/usr/bin/env python3
from .make_output import OutputFile
from .walls import Walls
from .images_creation import Images
from mazegen import MazeGenerator
from typing import Any, Generator
from time import sleep
from mlx import Mlx
import random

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
FIVE = 53
NUM_FIVE = 65437
SIX = 54
NUM_SIX = 65432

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
                     maze_x: int, maze_y: int, foot: int) -> int:
    """
    Chooses the bigger size for the block size that can fit in the window,
    returning it's value

    Args:
        screen_x: Width of the screen in pixels
        screen_y: Height of the screen in pixels
        maze_x: Width of the maze in blocks
        maze_y: Height of the maze in blocks
        foot: Height of the footnote

    Return:
        int: Best block size (from 36 to 12) to fit the maze on the screen.
    """

    for sz in range(36, 0, -12):
        if maze_x * sz + (sz // 3 * 2) > screen_x:
            continue
        elif maze_y * sz + (sz // 3 * 2) + foot > screen_y:
            continue
        else:
            return sz
    if maze_x * 12 + (sz // 3 * 2) > screen_x:
        raise Exception(f"Width of {maze_x} is too wide for this screen")
    else:
        raise Exception(f"Height of {maze_y} is too high for this screen")


class Window():
    """
    Class that handles the creation of the window, seeing wich is the best
    size for the maze block so that the window can fit the screen.
    """

    def __init__(self, name: str, generator: MazeGenerator) -> None:
        """
        Starts the window of the generator, carring references of all the data

        Args:
            name: The name of the generator/Window
            generator: Algorithms to create a maze and the configuration data
        """

        self.gen = generator
        self._name = name
        self._block_size = 36
        try:
            maze_w = generator.pairs["WIDTH"]
            maze_h = generator.pairs["HEIGHT"]
        except KeyError as err:
            print(f"Initializing error on pairs: {err}")
        self._color = WHITE
        self._show_path = False
        try:
            self.mlx = Mlx()
            self.ptr = self.mlx.mlx_init()
            self._margin = self._block_size // 3
            mule, screen_x, screen_y = self.mlx.mlx_get_screen_size(self.ptr)
            self.width = maze_w * self._block_size + (self._margin * 2)
            self.foot = 20  # Footnote with the key info
            if self.width < 340:
                self.foot = 60
            elif self.width < 636:
                self.foot = 40
            self.height = (maze_h * self._block_size +
                           self._margin * 2 + self.foot)
            try:
                self._block_size = best_window_size(screen_x, screen_y,
                                                    maze_w, maze_h, self.foot)
                self._margin = self._block_size // 3
                self._wall_thickness = self._block_size // 6
                self.half_wall = self._wall_thickness // 2
                self.width = (maze_w * self._block_size) + (self._margin * 2)
                self.height = (maze_h * self._block_size +
                               self.foot + self._margin * 2)
                if self.height >= screen_y:
                    raise Exception("Screen can't fit the maze with key_info")
            except Exception as err:
                raise err
            self.window = self.mlx.mlx_new_window(
                self.ptr,
                self.width,
                self.height,
                self._name
            )
            self.mlx.mlx_clear_window(self.ptr, self.window)
            self.walls = Walls(self._block_size + self._wall_thickness,
                               self._color, self)
            self.images = Images(self, self._block_size + self._wall_thickness,
                                 self._wall_thickness)
        except Exception as err:
            raise Exception(f"Initializing window: {err}")

    def put_key_info(self) -> None:
        """Put the keys info (string) on the bottom of the screen,
        accordingly to window size"""
        self.mlx.mlx_sync(self.ptr, 3, self.window)
        try:
            if self.foot == 20:
                self.mlx.mlx_string_put(self.ptr, self.window,
                                        self._margin,
                                        self.height - 20 - (self._margin // 2),
                                        WHITE,
                                        "1: Regen; 2: Creation; 3: Path; " +
                                        "4: Path flow 5: Color; 6: Quit")
            elif self.foot == 40:
                self.mlx.mlx_string_put(self.ptr, self.window,
                                        self._margin,
                                        self.height - 40 - (self._margin // 2),
                                        WHITE,
                                        "1: Regen; 2: Creation; 3: Path;")
                self.mlx.mlx_string_put(self.ptr, self.window,
                                        self._margin,
                                        self.height - 20 - (self._margin // 2),
                                        WHITE,
                                        "4: Path flow; 5: Color; 6: Quit")
            else:
                self.mlx.mlx_string_put(self.ptr, self.window,
                                        self._margin,
                                        self.height - 60 - (self._margin // 2),
                                        WHITE,
                                        "1: Regen; 2: Creation;")
                self.mlx.mlx_string_put(self.ptr, self.window,
                                        self._margin,
                                        self.height - 40 - (self._margin // 2),
                                        WHITE,
                                        "3: Path; 4: Path flow;")
                self.mlx.mlx_string_put(self.ptr, self.window,
                                        self._margin,
                                        self.height - 20 - (self._margin // 2),
                                        WHITE,
                                        "5: Color; 6: Quit")
        except Exception as err:
            raise Exception(f"Putting key_info: {err}")

    def path_handler(self, slow: bool = False) -> None:
        """Handles the show/hide path command,
        calling the needed function and changing the show_path flag."""

        from screen_output.put_maze import fast_path, slow_path

        try:
            if self._show_path is True:
                self._show_path = False
                fast_path(self)
            else:
                self._show_path = True
                if slow is True:
                    slow_path(self)
                else:
                    fast_path(self)
        except Exception as err:
            raise err

    def close_window(self, mule: Any) -> None:
        """
        Properly close the generator, destroying images, window and pointer,
        to avoid memory leaks.

        Args:
            mule: A parameter on the mlx function that we don't have a use.
        """

        try:
            self.walls.destroy(self)
            self.images.destroy(self)
            self.mlx.mlx_destroy_window(self.ptr, self.window)
            self.mlx.mlx_release(self.ptr)
        except Exception as err:
            print(f"Closing window: {err}")

    def change_color(self) -> None:
        """Change in between the colors for the walls images."""

        try:
            if self.gen.pairs["COLORS"] == 'random':
                self._color = random.randint(0x000001ff, 0xffffffff) | 0xff
                self.images.school.fill_center(
                    int(self._wall_thickness * 1.5),
                    random.randint(0x000001ff, 0xffffffff) | 0xff, self)
            else:
                if self._color == WHITE:
                    self._color = LIME
                else:
                    self._color = WHITE
                self.images.school.fill_center(
                    int(self._wall_thickness * 1.5), self._color, self)
            self.walls.color_update(self._color, self)
        except Exception as err:
            raise err

    def is_empty(self, maze: list[list[int]]) -> bool:
        """
        Checks if the maze is empty.
        If so, already sets slow_maze empty.

        Args:
            maze: The maze currently being generated.

        Return:
            Boolean if maze is empty or not
        """
        try:
            for row in range(len(maze)):
                for col in range(len(maze[0])):
                    if maze[row][col] != self.gen.maze.maze[row][col]:
                        return False
            self.slow_maze = [row[:] for row in self.gen.maze.maze]
            return True
        except Exception as err:
            raise Exception(f"is_empty: {err}")

    def changed_cell(self, maze: list[list[int]]
                     ) -> Generator[tuple[int, int], None, None]:
        """
        Iterates from last point changed (or entry if first call), finding the
        cell changed.
        It then updates the slow_maze and return the cell coordinates.

        Args:
            maze: The maze currently being generated.

        Return:
            Tuple with the row and collumn of the coordinate.
        """
        try:
            for y in range(len(maze)):
                for x in range(len(maze[0])):
                    if maze[y][x] != self.slow_maze[y][x]:
                        self.slow_maze[y][x] = maze[y][x]
                        yield (y, x)
        except Exception as err:
            raise Exception(f"changed_cell: {err}")

    def new_maze(self, animation: bool = False) -> None:
        """
        Uses the generator to create a new maze, showing or not it's creation.

        Args:
            animation: Boolean to decide if creation is displayed.
        """

        from screen_output.put_maze import put_maze, put_cell
        try:
            pause: float = 2.5 / (self.gen.maze.width * self.gen.maze.height)
            self.gen.empty_maze()
            self.gen.put_42()
            self.slow_maze = [row[:] for row in self.gen.maze.maze]
            self._show_path = False
            if animation:
                self.mlx.mlx_clear_window(self.ptr, self.window)
                self.put_key_info()
                put_maze(self)
            if self.gen.pairs["ALGORITHM"] == 'both':
                wilson_alg = self.gen.wilson_algorithm()
                for maze in wilson_alg:
                    if animation is True:
                        if not self.is_empty(maze):
                            changes = self.changed_cell(maze)
                            for change in changes:
                                row, col = change
                                put_cell(self, row, col, False)
                                if pause >= 0.001:
                                    sleep(pause // 2)
                        else:
                            self.mlx.mlx_clear_window(self.ptr, self.window)
                            self.put_key_info()
                            put_maze(self)
            recursive_alg = self.gen.recursive_algorithm()
            for maze in recursive_alg:
                if animation is True:
                    changes = self.changed_cell(maze)
                    for change in changes:
                        row, col = change
                        put_cell(self, row, col)
                        if pause >= 0.001:
                            sleep(pause)
            if not animation:
                self.mlx.mlx_clear_window(self.ptr, self.window)
                self.put_key_info()
                put_maze(self)
            output = OutputFile(self.gen.pairs)
            output.open_and_write(self.gen.maze.maze, self.gen.path_str)
        except Exception as err:
            print(f"Generating new maze: {err}")

    def key_handler(self, key_num: int, mule: Any) -> None:
        """
        Handles the key press done on the generator

        Args:
            key_num: The number of the key pressed.
            mule: A parameter on the mlx function that we don't have a use.
        """

        from screen_output.put_maze import put_maze

        if key_num in (ONE, NUM_ONE):
            print(f"Generating new maze with key: {key_num}")  # debugg
            self.new_maze(False)
        elif key_num in (TWO, NUM_TWO):
            print(f"Show maze creation with key: {key_num}")  # debugg
            try:
                self._show_path = False
                self.new_maze(True)
                output = OutputFile(self.gen.pairs)
                output.open_and_write(self.gen.maze.maze, self.gen.path_str)
            except Exception as err:
                print(f"Generating new creation maze: {err}")
        elif key_num in (THREE, NUM_THREE, FOUR, NUM_FOUR):
            print(f"Hiding/Showing path with key: {key_num}")  # debugg
            try:
                slow = False
                if key_num == FOUR or key_num == NUM_FOUR:
                    slow = True
                self.path_handler(slow)
            except Exception as err:
                print(f"Error trying to show/hide path: {err}")
        elif key_num in (FIVE, NUM_FIVE):
            print(f"Changing maze colors with key: {key_num}")  # debugg
            try:
                self.change_color()
                put_maze(self)
            except Exception as err:
                print(f"Changing wall's colors: {err}")
        elif key_num in (ESC, SIX, NUM_SIX):
            print(f"Quiting in key_handler with key: {key_num}")  # debugg
            self.close_window(None)
        else:  # debuug
            print(f"Key {key_num} has no action attributed")  # debugg


def display_mlx(generator: MazeGenerator) -> None:
    """
    Starts the creation of the first maze, creates the window to display it,
    and keeps the loop for key handlers running.

    Args:
        generator: Algorithms to create a maze and the configuration data
    """

    from screen_output.put_maze import put_maze

    try:
        print("Creating first maze. Please wait...")
        generator.empty_maze()
        generator.put_42()
        if generator.pairs["ALGORITHM"] == 'both':
            wilson_alg = generator.wilson_algorithm()
            for maze in wilson_alg:
                continue
        recursive_alg = generator.recursive_algorithm()
        for maze in recursive_alg:
            continue
    except Exception as err:
        print(f"Error creating first maze: {err}")
        exit(2)
    try:
        print("Opening the window...")
        win = Window("A-Maze-ing", generator)
        win.mlx.mlx_clear_window(win.ptr, win.window)
        win.put_key_info()
        put_maze(win)
    except Exception as err:
        print(f"Error displaying first maze: {err}")
        exit(3)
    win.mlx.mlx_key_hook(win.window, win.key_handler, None)
    win.mlx.mlx_hook(win.window, 33, 0, win.close_window, None)
    win.mlx.mlx_loop(win.ptr)
