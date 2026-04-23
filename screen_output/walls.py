#!/usr/bin/env/ python3

from screen_output.image_data import ImgData
from typing import Any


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

    try:
        r, g, b, a = image.get_color_data(color, image.endian)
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
    except Exception as err:
        raise err


class Walls():

    def __init__(self, img_size: int, color: int, win: Any) -> None:
        """
        Create the images for the 4 walls, accordingly to the block size.

        Args:
            img_size: The block size + wall width
            color: The color to create the wall
            win: The window class with the mlx data needed to create images.
        """

        self.north = ImgData()
        self.south = ImgData()
        self.east = ImgData()
        self.west = ImgData()
        try:
            self.north.initiate_data(win.mlx.mlx_new_image(win.ptr, img_size,
                                     img_size), win.mlx, img_size, img_size)
            self.south.initiate_data(win.mlx.mlx_new_image(win.ptr, img_size,
                                     img_size), win.mlx, img_size, img_size)
            self.east.initiate_data(win.mlx.mlx_new_image(win.ptr, img_size,
                                    img_size), win.mlx, img_size, img_size)
            self.west.initiate_data(win.mlx.mlx_new_image(win.ptr, img_size,
                                    img_size), win.mlx, img_size, img_size)
        except Exception as err:
            print(f"Couldn't initiate walls's data: {err}")
        try:
            set_color(self.north, win._wall_thickness, color, "N")
            set_color(self.south, win._wall_thickness, color, "S")
            set_color(self.east, win._wall_thickness, color, "E")
            set_color(self.west, win._wall_thickness, color, "W")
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
            if self.north is not None and self.north.img is not None:
                win.mlx.mlx_destroy_image(win.ptr, self.north.img)
            if self.south is not None and self.south.img is not None:
                win.mlx.mlx_destroy_image(win.ptr, self.south.img)
            if self.east is not None and self.east.img is not None:
                win.mlx.mlx_destroy_image(win.ptr, self.east.img)
            if self.west is not None and self.west.img is not None:
                win.mlx.mlx_destroy_image(win.ptr, self.west.img)
        except Exception as err:
            raise Exception(f"Destroying images: {err}")
