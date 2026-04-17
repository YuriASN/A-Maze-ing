class Maze:
    """Initialize an empty maze with exterior walls and 42 pattern.
    
    This class creates the base maze structure with all exterior walls set
    and the special 42 pattern drawn inside using fully closed cells.
    
    Attributes:
        width (int): Width of the maze in cells.
        height (int): Height of the maze in cells.
        maze (list[list[int]]): 2D grid where each cell is an integer representing wall configuration.
    """

    def __init__(self, width: int, height: int) -> None:
        """Initialize maze structure with given dimensions and exterior walls.
        
        Creates a maze grid of specified dimensions with cells initialized to 0,
        then adds walls on all exterior borders (north, south, east, west).
        
        Args:
            width (int): Width of the maze in cells. Minimum 8.
            height (int): Height of the maze in cells. Minimum 6.
        """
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
        """Add walls to a cell and update neighboring cell wall configurations.
        
        Sets all four walls (north, east, south, west) to a given cell,
        and updates the corresponding wall bits in neighboring cells to 
        maintain grid coherence. Also marks cell with visited flag (bit 4).
        
        Args:
            y (int): Y-coordinate of the cell to wall.
            x (int): X-coordinate of the cell to wall.
        """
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
        """Draw the special 42 pattern in the center of the maze.
        
        Calculates the center coordinates of the maze and creates a 42-shaped
        pattern using fully closed cells. This pattern must be visible when
        the maze is visually represented.
        """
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
