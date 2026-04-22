#!/usr/bin/env python3

from mlx import Mlx
from typing import Any


class ImgData:
    """Structure for image data. Carring the image and useful data of it."""

    def __init__(self):
        self.img = None
        self.width = 0
        self.height = 0
        self.total_bytes = 0
        self.data = None
        self.sl = 0  # size line
        self.bpp = 0  # bits per pixel
        self.endian = 0

    def set_transparency(self) -> None:
        """
        Sets the alpha data of the pixel (tranparency) to zero,
        leaving transparency at 100%.

        Args:
            image: The class with the image to put transparent and it's data.
        """

        try:
            for y in range(self.height):
                for x in range(self.width):
                    i = y * self.sl + x * 4
                    self.data[i + 3] = 0
        except Exception as err:
            raise Exception(f"Couldn't set tranparency: {err}")

    def initiate_data(self, image: Any, mlx: Mlx,
                      width: int, height: int) -> None:
        """
        Receives an image and create a class for it retrieving all it's data.

        Args:
            image: The image mlx image.
            mlx: The instance of Mlx functions being used by the program.
            width: The widht of the image.
            height: The height of the image.
        """

        if image is None:
            raise Exception("Can't create image class: No image found")
        try:
            self.img = image
            self.data, self.bpp, self.sl, self.endian = \
                mlx.mlx_get_data_addr(image)
            self.total_bytes = len(self.data)
            self.width = width
            self.height = height
            self.set_transparency()
        except Exception as err:
            raise err

    @staticmethod
    def get_color_data(color: int, endian: int) -> list:
        """
        Returns the RGBA values of the color, on the received endian order.

        Args:
            color: The color to ttransform the values.
            endian: The endian of the image you want to set the color to.

        Return:
            The value of each primary color and it's transparency,
            on the image's endian order.
        """

        r = (color >> 24) & 0xFF
        g = (color >> 16) & 0xFF
        b = (color >> 8) & 0xFF
        a = color & 0xFF
        if (endian == 1):
            return [r, g, b, a]
        return [b, g, r, a]

    def full_fill(self, color: int, win: Any) -> None:
        """
        Fills the whole image with the color passed as parameter.

        Args:
            color: The color to fill the whole image with.
        """

        r, g, b, a = self.get_color_data(color, self.endian)
        for row in range(self.height):
            for col in range(self.width):
                i = row * self.sl + col * 4
                self.data[i + 0] = r
                self.data[i + 1] = g
                self.data[i + 2] = b
                self.data[i + 3] = a
        # Makes sure that image is ready for use before mlx touch it again
        win.mlx.mlx_sync(win.ptr, 1, self.img)

    def fill_center(self, border: int, color: int, win: Any) -> None:
        """
        Fills the center of the image with the color passed as parameter,
        leaving the borders transparent.

        Args:
            border: The size in pixels of the borders to leave transparent.
            color: The color to fill the middle of it
        """

        r, g, b, a = self.get_color_data(color, self.endian)
        for col in range(border, self.width - border):
            for row in range(border, self.height - border):
                i = row * self.sl + col * 4
                self.data[i + 0] = r
                self.data[i + 1] = g
                self.data[i + 2] = b
                self.data[i + 3] = a
        # Makes sure that image is ready for use before mlx touch it again
        win.mlx.mlx_sync(win.ptr, 1, self.img)
