from read_input import ReadConfig
from print_ascii import Display
from create_maze import Maze
from algoritms import AlgorithmPrim, AlgorithmRecursive
from valid_output import OutputFile

class Initialize():
    def __init__(self) -> None:
        self.pairs = {}
        self.path = ""

    def check_pairs(self) -> bool:
        try:
            self.pairs = ReadConfig("config.txt").return_configs()
        except Exception as e:
            self.pairs = {}
            print(e)
        return  not self.pairs == {}

    def empty_maze(self) -> None:
        self.maze = Maze(self.pairs['WIDTH'], self.pairs['HEIGHT'])
        self.maze.create_42()

    def prim_algorithm(self, animation: bool = False) -> None:
        self.prim = AlgorithmPrim(self.maze.maze, self.pairs['ENTRY'],
                                self.pairs['EXIT'], self.pairs['SEED'])
        self.prim.first_path(animation)
        self.path = self.prim.path

    def recursive_algorithm(self, algorithm: str, animation: bool = False) -> None:
        if algorithm == 'both':
            r = AlgorithmRecursive(self.maze.maze, self.pairs['ENTRY'],
                                   self.pairs['EXIT'], self.pairs['SEED'],
                                   self.prim.dir)
        else:
            r = AlgorithmRecursive(self.maze.maze, self.pairs['ENTRY'],
                                   self.pairs['EXIT'], self.pairs['SEED'])
        r.create_all_maze(animation)
        self.path = r.path_save

    def run_ascii(self, algorithm) -> None:
        run = True
        animation = False
        colours = ["\033[0m", "\033[32m", "\033[31m"]
        i = 0
        while run:
            path = False
            show = False
            self.empty_maze()
            if algorithm == 'both':
                self.prim_algorithm(animation)
            self.recursive_algorithm(algorithm, animation)
            display = True
            while run and display:
                if path:
                    Display(self.maze.maze, self.pairs['ENTRY'],
                            self.pairs['EXIT'],
                            self.path).render(show, colours[i])
                else:
                    Display(self.maze.maze, self.pairs['ENTRY'],
                            self.pairs['EXIT'], '').render(show, colours[i])
                show = False
                animation = False
                print("\n=== A-Maze-ing ===")
                print("1 - Re-generate a new maze")
                print("2 - Re-generate a new maze step by step")
                print("3 - Show/Hide path from entry to exit")
                print("4 - Path show step by step")
                print("5 - Rotate maze colors")
                print("6 or else - Quit")
                choice = input("Choice? (1-5): ")
                if choice == "1":
                    display = False
                elif choice == "2":
                    animation = True
                    display = False
                elif choice == "3":
                    if path:
                        path = False
                    else:
                        path = True
                elif choice == "4":
                    show = True
                elif choice == "5":
                    i = (i + 1) % 3
                else:
                    run = False

    def choose_and_run(self) -> None:
        if self.check_pairs():
            algorithm = self.pairs['ALGORITHM']
            if self.pairs['DISPLAY'] == 'ascii':
                self.run_ascii(algorithm)
            if self.pairs['DISPLAY'] == 'mlx':
                pass
            output = OutputFile(self.pairs)
            output.open_and_write(self.maze.maze, self.path)
        


if __name__ == "__main__":
    m = Initialize().choose_and_run()


"""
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
                                pairs['EXIT'], pairs['SEED'])
        r.create_all_maze(animated = True)
        Display(maze.maze, pairs['ENTRY'], pairs['EXIT'],
                    r.path_save).render()
"""