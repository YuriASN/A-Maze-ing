#!/usr/bin/env/ python3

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

    def initiate_data(self, image: any, mlx: Mlx, size: int) -> None:
        """Pass the data for image to the class"""
        if image is None:
            raise Exception("Can't create image")
        try:
            self.img = image
            self.data, self.bpp, self.sl, self.endian = \
                mlx.mlx_get_data_addr(image)
            self.total_bytes = len(self.data)
            self.width = size
            self.height = size
            self.set_transparency(self)
        except Exception as err:
            raise err


def set_color(image: ImgData, wall_thickness: int,
              color: int, wall: str) -> None:
    """Set the lines of the wall images accordingly to it's direction.
    The rest of the image is transparent"""

    def get_color_data(color: int, endian: int) -> list[int, int, int, int]:
        """Returns the color as RGBA data"""

        r = (color >> 24) & 0xFF
        g = (color >> 16) & 0xFF
        b = (color >> 8) & 0xFF
        a = color & 0xFF
        if (endian == 1):
            return [r, g, b, a]
        return [b, g, r, a]

    r, g, b, a = get_color_data(color, image.endian)
    if wall == "N":
        for y in range(wall_thickness):
            for x in range(image.width):
                i = y * image.sl + x * 4
                image.data[i + 0] = r
                image.data[i + 1] = g
                image.data[i + 2] = b
                image.data[i + 3] = a
    elif wall == "S":
        for y in range(image.height - wall_thickness, image.height):
            for x in range(image.width):
                i = y * image.sl + x * 4
                image.data[i + 0] = r
                image.data[i + 1] = g
                image.data[i + 2] = b
                image.data[i + 3] = a
    elif wall == "E":
        for y in range(image.height):
            for x in range(image.width - wall_thickness, image.width):
                i = y * image.sl + x * 4
                image.data[i + 0] = r
                image.data[i + 1] = g
                image.data[i + 2] = b
                image.data[i + 3] = a
    elif wall == "W":
        for y in range(image.height):
            for x in range(wall_thickness):
                i = y * image.sl + x * 4
                image.data[i + 0] = r
                image.data[i + 1] = g
                image.data[i + 2] = b
                image.data[i + 3] = a


class Walls():
    def __init__(self, img_size: int, color: int, win: any) -> None:  # how to import window without loop to change type any
        """Create the images for the 4 walls,
        accordingly to the block size"""
        self.north = ImgData()
        self.south = ImgData()
        self.east = ImgData()
        self.west = ImgData()
        try:
            self.north.initiate_data(win.mlx.mlx_new_image(win.ptr, img_size,
                                     img_size), win.mlx, img_size)
            self.south.initiate_data(win.mlx.mlx_new_image(win.ptr, img_size,
                                     img_size), win.mlx, img_size)
            self.east.initiate_data(win.mlx.mlx_new_image(win.ptr, img_size,
                                    img_size), win.mlx, img_size)
            self.west.initiate_data(win.mlx.mlx_new_image(win.ptr, img_size,
                                    img_size), win.mlx, img_size)
        except Exception as err:
            print(f"Couldn't initiate walls's data: {err}")
        try:
            set_color(self.north, win._wall_thickness, color, "N")
            set_color(self.south, win._wall_thickness, color, "S")
            set_color(self.east, win._wall_thickness, color, "E")
            set_color(self.west, win._wall_thickness, color, "W")
        except Exception as err:
            print(f"Coloring wall's images: {err}")

    def color_update(self, color: int, win: any) -> None:
        try:
            set_color(self.north, win._wall_thickness, color, "N")
            set_color(self.south, win._wall_thickness, color, "S")
            set_color(self.east, win._wall_thickness, color, "E")
            set_color(self.west, win._wall_thickness, color, "W")
        except Exception as err:
            print(f"Couldn't update wall's color: {err}")

    def destroy(self, win: any) -> None:  # how to import window to change type any
        """Destroy all walls if existing."""
        if self.north is not None and self.north.img is not None:
            win.mlx.mlx_destroy_image(win.ptr, self.north.img)
        if self.south is not None and self.south.img is not None:
            win.mlx.mlx_destroy_image(win.ptr, self.south.img)
        if self.east is not None and self.east.img is not None:
            win.mlx.mlx_destroy_image(win.ptr, self.east.img)
        if self.west is not None and self.west.img is not None:
            win.mlx.mlx_destroy_image(win.ptr, self.west.img)
