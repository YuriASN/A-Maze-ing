#!/usr/bin/env python3

from screen_output.image_data import ImgData
from typing import Any

# Colors R, G, B, A
WHITE: int = 0xffffffff
BLACK: int = 0x000000ff
RED: int = 0xff0000ff
BLUE: int = 0x0000ffff
SEAGREEN: int = 0x04deb180  # A bit transparent


class Images():
    def __init__(self, win: Any, width: int, wall_size: int) -> None:
        """
        Creates square images for Entry and Exit.
        Rectangular images for showing and clearing path.
        Line images to show path line by line.

        Args:
            win: The window class with the mlx data needed to create images.
            width: The width of the block size being used.
            wall_size: The size of the walls being used.
        """

        # Lenght of the image is only in between the walls
        line_lenght = width - wall_size * 2
        try:
            self.entry = ImgData(win.mlx.mlx_new_image(
                    win.ptr, width, width), win.mlx, width, width)
            self.exit = ImgData(win.mlx.mlx_new_image(
                    win.ptr, width, width), win.mlx, width, width)

            self.up_line = ImgData(win.mlx.mlx_new_image(
                win.ptr, 1, line_lenght), win.mlx, 1, line_lenght)
            self.down_line = ImgData(win.mlx.mlx_new_image(
                win.ptr, line_lenght, 1), win.mlx, line_lenght, 1)
            self.clear_up_line = ImgData(win.mlx.mlx_new_image(
                win.ptr, 1, line_lenght), win.mlx, 1, line_lenght)
            self.clear_down_line = ImgData(win.mlx.mlx_new_image(
                win.ptr, line_lenght, 1), win.mlx, line_lenght, 1)

            self.full_up = ImgData(win.mlx.mlx_new_image(
                win.ptr, win._block_size, line_lenght),
                win.mlx, win._block_size, line_lenght)
            self.full_down = ImgData(win.mlx.mlx_new_image(
                win.ptr, line_lenght, win._block_size),
                win.mlx, line_lenght, win._block_size)
            self.clear_up = ImgData(win.mlx.mlx_new_image(
                win.ptr, win._block_size, line_lenght),
                win.mlx, win._block_size, line_lenght)
            self.clear_down = ImgData(win.mlx.mlx_new_image(
                win.ptr, line_lenght, win._block_size),
                win.mlx, line_lenght, win._block_size)

            self.school = ImgData(win.mlx.mlx_new_image(
                win.ptr, width, width), win.mlx, width, width)
        except Exception as err:
            print(f"Creating images: {err}")
        try:
            self.entry.fill_center(wall_size, BLUE, win)
            self.exit.fill_center(wall_size, RED, win)
            self.school.fill_center(wall_size + wall_size // 2, WHITE, win)
            self.up_line.full_fill(SEAGREEN, win)
            self.down_line.full_fill(SEAGREEN, win)
            self.clear_up_line.full_fill(BLACK, win)
            self.clear_down_line.full_fill(BLACK, win)
            self.full_up.full_fill(SEAGREEN, win)
            self.full_down.full_fill(SEAGREEN, win)
            self.clear_up.full_fill(BLACK, win)
            self.clear_down.full_fill(BLACK, win)
        except Exception as err:
            print(f"Filling images: {err}")

    def destroy(self, win: Any) -> None:
        """
        Destroy all the images existing in the Images class

        Args:
            win: The window class with the mlx data needed to create images.
        """

        try:
            if self.entry and self.entry.img:
                win.mlx.mlx_destroy_image(win.ptr, self.entry.img)
            if self.exit and self.exit.img:
                win.mlx.mlx_destroy_image(win.ptr, self.exit.img)
            if self.up_line and self.up_line.img:
                win.mlx.mlx_destroy_image(win.ptr, self.up_line.img)
            if self.down_line and self.down_line.img:
                win.mlx.mlx_destroy_image(win.ptr, self.down_line.img)
            if self.clear_up_line and self.clear_up_line.img:
                win.mlx.mlx_destroy_image(win.ptr, self.clear_up_line.img)
            if self.clear_down_line and self.clear_down_line.img:
                win.mlx.mlx_destroy_image(win.ptr, self.clear_down_line.img)
            if self.full_up and self.full_up.img:
                win.mlx.mlx_destroy_image(win.ptr, self.full_up.img)
            if self.full_down and self.full_down.img:
                win.mlx.mlx_destroy_image(win.ptr, self.full_down.img)
            if self.clear_up and self.clear_up.img:
                win.mlx.mlx_destroy_image(win.ptr, self.clear_up.img)
            if self.clear_down and self.clear_down.img:
                win.mlx.mlx_destroy_image(win.ptr, self.clear_down.img)
            if self.school and self.school.img:
                win.mlx.mlx_destroy_image(win.ptr, self.school.img)
        except Exception as err:
            raise Exception(f"Destroying images: {err}")
