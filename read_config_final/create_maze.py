class Maze:
    """Initialize the empty maze with the 42 pattern inside."""
    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height
        self.maze = [
            [0 for _ in range(self.width)] for _ in range(self.height)
        ]
        for i in range(self.height):
            self.maze[i][0] += 8
            self.maze[i][self.width - 1] += 2
        for i in range(self.width):
            self.maze[0][i] += 1
            self.maze[self.height - 1][i] += 4

    def add_walls(self, y: int, x: int) -> None:
        """Adds the exterior walls of the maze."""
        walls = 15
        if walls & 1 and y > 0:
            self.maze[y - 1][x] |= 4
        if walls & 2 and x < self.width - 1:
            self.maze[y][x + 1] |= 8
        if walls & 4 and y < self.height - 1:
            self.maze[y + 1][x] |= 1
        if walls & 8 and x > 0:
            self.maze[y][x - 1] |= 2
        self.maze[y][x] = walls + 16 + 32

    def create_42(self) -> None:
        """Create the 42 pattern inside the maze."""
        i = 0
        j = 0
        if self.width == 8:
            i = 1
        if self.height == 6:
            j = 1
        w = self.width // 2 - i
        h = self.height // 2 - j
        self.add_walls(h - 2, w - 3)
        self.add_walls(h - 1, w - 3)
        self.add_walls(h, w - 3)
        self.add_walls(h, w - 2)
        self.add_walls(h, w - 1)
        self.add_walls(h + 1, w - 1)
        self.add_walls(h + 2, w - 1)

        self.add_walls(h - 2, w + 1)
        self.add_walls(h - 2, w + 2)
        self.add_walls(h - 2, w + 3)
        self.add_walls(h - 1, w + 3)
        self.add_walls(h, w + 3)
        self.add_walls(h, w + 2)
        self.add_walls(h, w + 1)
        self.add_walls(h + 1, w + 1)
        self.add_walls(h + 2, w + 1)
        self.add_walls(h + 2, w + 2)
        self.add_walls(h + 2, w + 3)
