#!/usr/bin/env python3

from image_data import ImgData

# Colors R, G, B, A
RED: int = 0xff0000ff
BLUE: int = 0x0000ffff
SEAGREEN: int = 0x04deb1ff
TRASNPARENT: int = 0x00000000


class Images():

    def __init__(self, win: any, width: int, wall_size: int) -> None: #how to import window here to change the any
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
        except Exception as err:
            print(f"Creating images: {err}")
        self.entry.fill_center(wall_size, BLUE)
        self.exit.fill_center(wall_size, RED)
        self.up_line.full_fill(SEAGREEN)
        self.down_line.full_fill(SEAGREEN)
