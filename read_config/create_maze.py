class Maze:
    """Initialize the empty maze with the 42 pattern inside."""
    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height
        self.maze = [[0 for _ in range(self.width)] for _ in range(self.height)]
        for i in range(self.height):
            self.maze[i][0] += 8
            self.maze[i][self.width - 1] += 2
        for i in range(self.width):
            self.maze[0][i] += 1
            self.maze[self.height - 1][i] += 4

    def create_42(self) -> None:
        """Create the 42 pattern inside the maze."""
        i = 0
        if self.width == 8 and self.height == 6:
            i = 1
        w = self.width // 2 - i
        h = self.height // 2 - i
        self.maze[h - 2][w - 3] = 15 + 16
        self.maze[h - 1][w - 3] = 15 + 16
        self.maze[h][w - 3] = 15 + 16
        self.maze[h][w - 2] = 15 + 16
        self.maze[h][w - 1] = 15 + 16
        self.maze[h + 1][w - 1] = 15 + 16
        self.maze[h + 2][w - 1] = 15 + 16

        self.maze[h - 2][w + 1] = 15 + 16
        self.maze[h - 2][w + 2] = 15 + 16
        self.maze[h - 2][w + 3] = 15 + 16
        self.maze[h - 1][w + 3] = 15 + 16
        self.maze[h][w + 3] = 15 + 16
        self.maze[h][w + 2] = 15 + 16
        self.maze[h][w + 1] = 15 + 16
        self.maze[h + 1][w + 1] = 15 + 16
        self.maze[h + 2][w + 1] = 15 + 16
        self.maze[h + 2][w + 2] = 15 + 16
        self.maze[h + 2][w + 3] = 15 + 16
