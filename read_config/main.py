from read_input import ReadConfig
from print_ascii import Display
from create_maze import Maze
from algoritms import AlgorithmPrim, AlgorithmRecursive

def run_ascii(pairs):
    run = True
    colours = ["\033[0m", "\033[32m", "\033[31m"]
    i = 0
    while run:
        path = False
        show = False
        maze = Maze(pairs['WIDTH'], pairs['HEIGHT'])
        maze.create_42()
        prim = AlgorithmPrim(maze.maze, pairs['ENTRY'],
                                pairs['EXIT'], pairs['SEED'])
        prim.first_path()
        r = AlgorithmRecursive(maze.maze, pairs['ENTRY'],
                                pairs['EXIT'], pairs['SEED'], prim.dir)
        r.create_all_maze()
        if pairs['DISPLAY'] == 'ascii':
            display = True
        while run and display:
            if path:
                Display(maze.maze, pairs['ENTRY'], pairs['EXIT'],
                        prim.path).render(show, colours[i])
            else:
                Display(maze.maze, pairs['ENTRY'],
                        pairs['EXIT'], '').render(show, colours[i])
            show = False
            print("\n=== A-Maze-ing ===")
            print("1 - Re-generate a new maze")
            print("2 - Show/Hide path from entry to exit")
            print("3 - Path show step by step")
            print("4 - Rotate maze colors")
            print("5 or else - Quit")
            choice = input("Choice? (1-4): ")
            if choice == "1":
                display = False
            elif choice == "2":
                if path:
                    path = False
                else:
                    path = True
            elif choice == "3":
                if show:
                    show = False
                else:
                    show = True
            elif choice == "4":
                i = (i + 1) % 3
            else:
                run = False


if __name__ == "__main__":
    try:
        pairs = ReadConfig("config.txt").return_configs()
    except Exception as e:
        pairs = {}
        print(e)
    if pairs != {}:
        if pairs['DISPLAY'] == 'ascii':
            run_ascii(pairs)