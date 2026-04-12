from backup.othes.read_input import ReadConfig
from backup.othes.print_ascii import Display
from backup.othes.create_maze import Maze
from backup.othes.algoritms import AlgorithmPrim, AlgorithmRecursive

if __name__ == "__main__":
    try:
        pairs = ReadConfig("config.txt").return_configs()
    except Exception as e:
        pairs = {}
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
