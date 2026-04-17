#!/usr/bin/env python3

from image_data import ImgData

# Colors R, G, B, A
WHITE: int = 0xffffffff
BLACK: int = 0x000000ff
RED: int = 0xff0000ff
BLUE: int = 0x0000ffff
SEAGREEN: int = 0x04deb180  # A bit transparent


class Images():
    def __init__(self, win: any, width: int, wall_size: int) -> None:
        """
        Creates square images for Entry and Exit, and a horizontal and
        vertical single pixel line width long for Path.
        Entry and Exit uses the full_width of the image, but writing only on
        the center of it using wall_size as a refference for the center.
        """

        self.entry = ImgData()
        self.exit = ImgData()
        self.up_line = ImgData()
        self.down_line = ImgData()
        self.clear_up = ImgData()
        self.clear_down = ImgData()
        self.school = ImgData()

        line_width = width - wall_size * 2
        try:
            self.entry.initiate_data(win.mlx.mlx_new_image(
                win.ptr, width, width), win.mlx, width, width)
            self.exit.initiate_data(win.mlx.mlx_new_image(
                win.ptr, width, width), win.mlx, width, width)
            self.up_line.initiate_data(win.mlx.mlx_new_image(
                win.ptr, 1, line_width), win.mlx, 1, line_width)
            self.down_line.initiate_data(win.mlx.mlx_new_image(
                win.ptr, line_width, 1), win.mlx, line_width, 1)
            self.clear_up.initiate_data(win.mlx.mlx_new_image(
                win.ptr, win._block_size, line_width),
                win.mlx, win._block_size, line_width)
            self.clear_down.initiate_data(win.mlx.mlx_new_image(
                win.ptr, line_width, win._block_size),
                win.mlx, line_width, win._block_size)
            self.school.initiate_data(win.mlx.mlx_new_image(
                win.ptr, width, width), win.mlx, width, width)
        except Exception as err:
            print(f"Creating images: {err}")
        self.entry.fill_center(wall_size, BLUE)
        self.exit.fill_center(wall_size, RED)
        self.school.fill_center(wall_size + 2, WHITE)
        self.up_line.full_fill(SEAGREEN)
        self.down_line.full_fill(SEAGREEN)
        self.clear_up.full_fill(BLACK)
        self.clear_down.full_fill(BLACK)

    def destroy(self, win: any) -> None:
        """Destroy all the images existing in the Images class"""

        try:
            if self.entry is not None and self.entry.img is not None:
                win.mlx.mlx_destroy_image(win.ptr, self.entry.img)
            if self.exit is not None and self.exit.img is not None:
                win.mlx.mlx_destroy_image(win.ptr, self.exit.img)
            if self.up_line is not None and self.up_line.img is not None:
                win.mlx.mlx_destroy_image(win.ptr, self.up_line.img)
            if self.down_line is not None and self.down_line.img is not None:
                win.mlx.mlx_destroy_image(win.ptr, self.down_line.img)
            if self.clear_up is not None and self.clear_up.img is not None:
                win.mlx.mlx_destroy_image(win.ptr, self.clear_up.img)
            if self.clear_down is not None and self.clear_down.img is not None:
                win.mlx.mlx_destroy_image(win.ptr, self.clear_down.img)
            if self.school is not None and self.school.img is not None:
                win.mlx.mlx_destroy_image(win.ptr, self.school.img)
        except Exception as err:
            raise f"Destroying images: {err}"
