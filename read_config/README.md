*This project has been created as part of the 42 curriculum by vaalexan, ysantos-.*

## Description

**mazegen** is a Python reusable module which as the class MazeGenerator and can be imported for a future project.
This classe creates perfect mazes using advanced algorithms (Wilson's algorithm combined with recursive backtracking).

### Key Features
- Random maze generation with seed support for reproducibility
- Perfect maze generation (single path between entry and exit)
- Hexadecimal output format for maze storage
- Automatic pathfinding from entry to exit
- Special "42" pattern embedded in every maze
- Modular, reusable code structure

## Variables format

### Path
- N = 0 = NORTH
- E = 1 = EAST
- S = 2 = SOUTH
- W = 3 = WEST

### Maze
- The maze is a list of list's of integer's, where the first list represents the first line (top line) of the maze and the last list represents the last line (bottom line) of the maze.
- Each integer in one list represents one cell of that line, the first integer of the list represents the first cell of the line and the last integer represents the last cell, from left to right.
- The integers came with some rules in terms of bits.

#### Rules and meaning of bits
 - 42 | Visited | West | South | East | North

1. The least significant digit (LSD) (last bit on the right) represents the **North wall**.
2. The penultimate bit represents the **East wall**.
3. The third bit represents the **South wall**.
4. The fourth bit represents the **West wall**.
5. The 5th bit indicate whether the cell has been "visited" or passed through during maze generation.
6. The 6th bit indicate wheter this cell bellongs to the 42 pattern.

Example: 42(decimal) = 101010 (binary)
- This cell has walls only in the east and west directions, has not been visited yet and bellongs to the 42 pattern




## Instructions

```python
from mazegen import MazeGenerator
from mazegen.algoritms import AlgorithmWilson, AlgorithmRecursive
from mazegen.mazegen import Maze

animation = False
algorithm = 'both'

### Initialize maze generator
generator = MazeGenerator()

### 2 options for input parameters
# 1 - pass the configuration file directly on the MazeGenerator class
# it reads the file checks for the errors and defines the pairs variable
generator.check_pais(file)

# 2 - define the pairs directly into the class
generator.pairs = {
    "WIDTH": 10,     # min = 8
    "HEIGHT": 10,    # min = 6
    "ENTRY": (1, 1), # inside the maze, not in the 42 pattern and diff from exit
    "EXIT": (9, 1),  # inside the maze, not in the 42 pattern and diff from entry
    "SEED": "42"     # an int in str format or empty ("")
}

### Create empty maze with the 42 pattern inside
generator.empty_maze()

### The 2 maze generation algoritms will yield all the steps they make during creation, for animation purposes, we can use them or not. There are also 2 option for maze creation.

# 1 - If we want to use both algorithms first we generate path from entry to exit using Wilson's algorithm
if algorithm == 'both':
    wilson_gen = generator.wilson_algorithm()
    for grid in wilson_gen:
        if animation:
            # your function to display the maze
            pass

# 2 - Then we generate the rest, or all, of the maze using recursive's algoritm.
# The recursive's algorithm will start from the end of Wilson's.
recursive_gen = generator.recursive_algorithm(animation)
for grid in recursive_gen:
    if animation:
        # your function to display the maze
        pass


### SOLUTION

# If needed the information given is saved in generator.pairs
print(f"Configuration information: {generator.pairs}")

# 1 - Receive the path in string format: "NESW"
print(f"Solution path in string format: {generator.path_str}")

# 2 - Receive the path in list format: "0123"
print(f"Solution path in list format: {generator.path}")

# The maze it self is saved in the generator.maze.maze
print("Final complete maze")
for row in generator.maze.maze:
    print(row)
```