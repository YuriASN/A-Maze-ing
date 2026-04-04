import read_input
from teste_ascii_v3 import Display

class Maze:
    def __init__(self, width: int, height: int, entry: tuple, exit: tuple) -> None:
        self.width = width
        self.height = height
        self.entry = entry
        self.exit = exit
    
    def create_maze_and_42(self) -> None:
        self.maze = [['0' for _ in range(self.width)] for _ in range(self.height)]
        w = self.width // 2
        h = self.height // 2
        self.maze[h - 2][w - 3] = 'F'
        self.maze[h - 1][w - 3] = 'F'
        self.maze[h][w - 3] = 'F'
        self.maze[h][w - 2] = 'F'
        self.maze[h][w - 1] = 'F'
        self.maze[h + 1][w - 1] = 'F'
        self.maze[h + 2][w - 1] = 'F'
        
        self.maze[h - 2][w + 1] = 'F'
        self.maze[h - 2][w + 2] = 'F'
        self.maze[h - 2][w + 3] = 'F'
        self.maze[h - 1][w + 3] = 'F'
        self.maze[h][w + 3] = 'F'
        self.maze[h][w + 2] = 'F'
        self.maze[h][w + 1] = 'F'
        self.maze[h + 1][w + 1] = 'F'
        self.maze[h + 2][w + 1] = 'F'
        self.maze[h + 2][w + 2] = 'F'
        self.maze[h + 2][w + 3] = 'F'



if __name__ == "__main__":
    pairs = read_input.ReadConfig("config.txt").return_configs()
    print(pairs)
    if pairs != None:
        maze = Maze(pairs['WIDTH'], pairs['HEIGHT'], pairs['ENTRY'], pairs['EXIT'])
        maze.create_maze_and_42()
        Display(maze.maze, pairs['ENTRY'], pairs['EXIT'], '').render()
