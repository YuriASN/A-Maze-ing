from backup.othes.read_input import ReadConfig
from backup.othes.print_ascii import Display
from backup.othes.algoritms import AlgorithmPrim, AlgorithmRecursive


class Maze:
    """Initialize the maze."""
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
        """Create the 42 pattern incide the maze."""
        w = self.width // 2
        h = self.height // 2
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


if __name__ == "__main__":
    try:
        pairs = ReadConfig("config.txt").return_configs()
    except Exception as e:
        print(e)
    if pairs != {}:
        maze = Maze(pairs['WIDTH'], pairs['HEIGHT'])
        maze.create_42()
        Display(maze.maze, pairs['ENTRY'], pairs['EXIT'], '').render()
        t = AlgorithmPrim(maze.maze, pairs['ENTRY'], pairs['EXIT'])
        t.first_path()
        print(t.dir)
        r = AlgorithmRecursive(maze.maze, pairs['ENTRY'], pairs['EXIT'], t.dir)
        r.create_all_maze()
        Display(maze.maze, pairs['ENTRY'], pairs['EXIT'], '').render()
        # input()
        if t.path != "":
            # Display(maze.maze, pairs['ENTRY'], pairs['EXIT'], t.path).render(True) para mostrar o caminho a aparecer
            Display(maze.maze, pairs['ENTRY'], pairs['EXIT'], t.path).render()
            print(t.path)
        else:
            Display(maze.maze, pairs['ENTRY'], pairs['EXIT'], '').render()
