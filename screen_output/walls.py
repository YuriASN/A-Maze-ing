#!/usr/bin/env/ python3

from screen_output.image_data import ImgData
from typing import Any

BLACK = 0x000000ff


def set_color(image: ImgData, wall_thickness: int,
              color: int, wall: str) -> None:
    """
    Fill the lines of the wall images accordingly to it's direction.
    The rest of the image stays transparent.

    Args:
        image: The Image class to have the line filled.
        wall_thickness: The width of the wall in pixels
        color: The color for the wall to be.
        wall: The placement of the wall on that maze position.
    """

    gap = 0
    if color is BLACK:
        gap = wall_thickness
    try:
        r, g, b, a = image.get_color_data(color, image.endian)
        if wall == "N":
            for y in range(wall_thickness):
                for x in range(gap, image.width - gap, 1):
                    i = y * image.sl + x * 4
                    image.data[i + 0] = r
                    image.data[i + 1] = g
                    image.data[i + 2] = b
                    image.data[i + 3] = a
        elif wall == "S":
            for y in range(image.height - wall_thickness, image.height):
                for x in range(gap, image.width - gap, 1):
                    i = y * image.sl + x * 4
                    image.data[i + 0] = r
                    image.data[i + 1] = g
                    image.data[i + 2] = b
                    image.data[i + 3] = a
        elif wall == "E":
            for y in range(gap, image.height - gap, 1):
                for x in range(image.width - wall_thickness, image.width):
                    i = y * image.sl + x * 4
                    image.data[i + 0] = r
                    image.data[i + 1] = g
                    image.data[i + 2] = b
                    image.data[i + 3] = a
        elif wall == "W":
            for y in range(gap, image.height - gap, 1):
                for x in range(wall_thickness):
                    i = y * image.sl + x * 4
                    image.data[i + 0] = r
                    image.data[i + 1] = g
                    image.data[i + 2] = b
                    image.data[i + 3] = a
    except Exception as err:
        raise err


class Walls():

    def __init__(self, img_size: int, color: int, win: Any) -> None:
        """
        Create the images for the 4 walls and it respective clear,
        accordingly to the block size. The clears clean only the path,
        leaving the tip of the wall behind as it's over put.

        Args:
            img_size: The block size + wall width
            color: The color to create the wall
            win: The window class with the mlx data needed to create images.
        """

        try:
            self.north = ImgData(win.mlx.mlx_new_image(win.ptr, img_size,
                                 img_size), win.mlx, img_size, img_size)
            self.north_clear = ImgData(win.mlx.mlx_new_image(win.ptr, img_size,
                                       img_size), win.mlx, img_size, img_size)
            self.south = ImgData(win.mlx.mlx_new_image(win.ptr, img_size,
                                 img_size), win.mlx, img_size, img_size)
            self.south_clear = ImgData(win.mlx.mlx_new_image(win.ptr, img_size,
                                       img_size), win.mlx, img_size, img_size)
            self.east = ImgData(win.mlx.mlx_new_image(win.ptr, img_size,
                                img_size), win.mlx, img_size, img_size)
            self.east_clear = ImgData(win.mlx.mlx_new_image(win.ptr, img_size,
                                      img_size), win.mlx, img_size, img_size)
            self.west = ImgData(win.mlx.mlx_new_image(win.ptr, img_size,
                                img_size), win.mlx, img_size, img_size)
            self.west_clear = ImgData(win.mlx.mlx_new_image(win.ptr, img_size,
                                      img_size), win.mlx, img_size, img_size)
        except Exception as err:
            print(f"Couldn't initiate walls's data: {err}")
        try:
            set_color(self.north, win._wall_thickness, color, "N")
            set_color(self.south, win._wall_thickness, color, "S")
            set_color(self.east, win._wall_thickness, color, "E")
            set_color(self.west, win._wall_thickness, color, "W")
            set_color(self.north_clear, win._wall_thickness, BLACK, "N")
            set_color(self.south_clear, win._wall_thickness, BLACK, "S")
            set_color(self.east_clear, win._wall_thickness, BLACK, "E")
            set_color(self.west_clear, win._wall_thickness, BLACK, "W")
        except Exception as err:
            print(f"Coloring wall's images: {err}")

    def color_update(self, color: int, win: Any) -> None:
        """
        Changes the color of every wall to the color received as a parameter.

        Args:
            color: The new color to be set to.
            win: The window class with the mlx data needed to create images.
        """
        try:
            set_color(self.north, win._wall_thickness, color, "N")
            # Makes sure that image is ready for use before mlx touch it again
            win.mlx.mlx_sync(win.ptr, 1, self.north.img)
            set_color(self.south, win._wall_thickness, color, "S")
            win.mlx.mlx_sync(win.ptr, 1, self.south.img)
            set_color(self.east, win._wall_thickness, color, "E")
            win.mlx.mlx_sync(win.ptr, 1, self.east.img)
            set_color(self.west, win._wall_thickness, color, "W")
            win.mlx.mlx_sync(win.ptr, 1, self.west.img)
        except Exception as err:
            print(f"Couldn't update wall's color: {err}")

    def destroy(self, win: Any) -> None:
        """
        Destroy all walls images.

        Args:
            win: The window class with the mlx data needed to create images.
        """
        try:
            win.mlx.mlx_destroy_image(win.ptr, self.north.img)
            win.mlx.mlx_destroy_image(win.ptr, self.south.img)
            win.mlx.mlx_destroy_image(win.ptr, self.east.img)
            win.mlx.mlx_destroy_image(win.ptr, self.west.img)
            win.mlx.mlx_destroy_image(win.ptr, self.north_clear.img)
            win.mlx.mlx_destroy_image(win.ptr, self.south_clear.img)
            win.mlx.mlx_destroy_image(win.ptr, self.east_clear.img)
            win.mlx.mlx_destroy_image(win.ptr, self.west_clear.img)
        except Exception as err:
            raise Exception(f"Destroying images: {err}")
