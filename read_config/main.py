from read_input import ReadConfig
from print_ascii import Display
from create_maze import Maze
from algoritms import AlgorithmPrim, AlgorithmRecursive

if __name__ == "__main__":
    try:
        pairs = ReadConfig("config.txt").return_configs()
    except Exception as e:
        pairs = {}
        print(e)
    if pairs != {}:
        maze = Maze(pairs['WIDTH'], pairs['HEIGHT'])
        maze.create_42()
        prim = AlgorithmPrim(maze.maze, pairs['ENTRY'],
                             pairs['EXIT'], pairs['SEED'])
        prim.first_path()
        r = AlgorithmRecursive(maze.maze, pairs['ENTRY'],
                               pairs['EXIT'], pairs['SEED'], prim.dir)
        r.create_all_maze()
        Display(maze.maze, pairs['ENTRY'], pairs['EXIT'], '').render()
        input()
        if prim.path != "":
            Display(maze.maze, pairs['ENTRY'], pairs['EXIT'],
                    prim.path).render()
            print(prim.path)
        else:
            Display(maze.maze, pairs['ENTRY'], pairs['EXIT'], '').render()
