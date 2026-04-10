#!/usr/bin/env python3

from mlx import Mlx


class ImgData:
    """Structure for image data"""
    def __init__(self):
        self.img = None
        self.width = 0
        self.height = 0
        self.total_bytes = 0
        self.data = None
        self.sl = 0  # size line
        self.bpp = 0  # bits per pixel
        self.endian = 0

    @staticmethod
    def set_transparency(image: "ImgData") -> None:
        """Sets the alpha data of the pixel (tranparency) to zero,
        leaving transparency at 100%"""
        try:
            for y in range(image.height):
                for x in range(image.width):
                    i = y * image.sl + x * 4
                    image.data[i + 3] = 0
        except Exception as err:
            raise Exception(f"Couldn't set tranparency: {err}")

    def initiate_data(self, image: any, mlx: Mlx,
                      width: int, height: int) -> None:
        """Pass the data for image to the class"""
        if image is None:
            raise Exception("Can't create image")
        try:
            self.img = image
            self.data, self.bpp, self.sl, self.endian = \
                mlx.mlx_get_data_addr(image)
            self.total_bytes = len(self.data)
            self.width = width
            self.height = height
            self.set_transparency(self)
        except Exception as err:
            raise err

    @staticmethod
    def get_color_data(color: int, endian: int) -> list[int, int, int, int]:
        """Returns the color as RGBA data"""

        r = (color >> 24) & 0xFF
        g = (color >> 16) & 0xFF
        b = (color >> 8) & 0xFF
        a = color & 0xFF
        if (endian == 1):
            return [r, g, b, a]
        return [b, g, r, a]

    def full_fill(self, color: int) -> None:
        """
        Fills the whole image with the color passed as parameter.
        """

        r, g, b, a = self.get_color_data(color, self.endian)
        for row in range(self.height):
            for col in range(self.width):
                i = row * self.sl + col * 4
                self.data[i + 0] = r
                self.data[i + 1] = g
                self.data[i + 2] = b
                self.data[i + 3] = a

    def fill_center(self, border: int, color: int) -> None:
        """
        Fills the center of the image with the color passed as parameter,
        leaving the borders transparent.
        """

        r, g, b, a = self.get_color_data(color, self.endian)
        for col in range(border, self.width - border):
            for row in range(border, self.height - border):
                i = row * self.sl + col * 4
                self.data[i + 0] = r
                self.data[i + 1] = g
                self.data[i + 2] = b
                self.data[i + 3] = a
