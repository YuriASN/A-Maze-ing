*This project has been created as part of the 42 curriculum by vaalexan, ysantos-.*

## Description

**mazegen** is a Python reusable module which as the class MazeGenerator and can be imported for a future project.
This classe creates perfect mazes using advanced algorithms (Wilson's algorithm combined with recursive backtracking).

### Key Features
- Random maze generation with seed support for reproducibility
- Perfect maze generation (single path between entry and exit)
- Hexadecimal output format for maze storage
- Automatic pathfinding from entry to exit
- Special "42" pattern optionally embedded in every maze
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

</br>

## Instructions

### Creation

```python
from mazegen import MazeGenerator

animation = False
algorithm = 'both'
```
**Instantiate maze generator**
```python
generator = MazeGenerator()
```
**Configurate**  
2 options for input parameters - both will confirm the parameters
1. Pass the configuration file directly on the MazeGenerator class
```python
generator.check_pairs(file)
```
The configuration file has to have lines with `KEY=VALUE` or comments starting with `#`.  

**Keys:**
| Key | Description | Example | Type |
|-----|-------------|---------|------|
| `WIDTH` | Maze width (cells) | `WIDTH=20` | int (≥8) |
| `HEIGHT` | Maze height (cells) | `HEIGHT=15` | int (≥6) |
| `ENTRY` | Entry coordinates (x,y) | `ENTRY=0,0` | tuple |
| `EXIT` | Exit coordinates (x,y) | `EXIT=19,14` | tuple |
**optional:**
| `SEED` | Random seed | "" (random) | integer or empty |
1. Pass a dict with the configurations
```python
pairs = {"WIDTH": "10", "HEIGHT": "10", 
         "ENTRY": "1,1", "EXIT": "9,1",
         "SEED": "42"} # SEED is optional
if not generator.check_pairs(pairs):
    print("Something wrong with the config file")
```
**Create empty maze**
```python
generator.empty_maze()
``` 
**Create the 42 pattern inside the maze (optional)**
```python
generator.put_42()
```
**Generate maze**  

The 2 maze generation algoritms will yield all the steps they make during creation, for animation purposes, we can use them or not. There are also 2 option for maze creation.

1. If we want to use both algorithms first we generate path from entry to exit using Wilson's algorithm
```python
if algorithm == 'both':
    wilson_gen = generator.wilson_algorithm()
    for grid in wilson_gen:
        if animation:
            # your function to display the grid (current maze generated)
            pass
```
2. Then we generate the rest, or all, of the maze using recursive's algoritm.  
In case Wilson's was used, the recursive's algorithm will continue on the maze previously created.
```python
recursive_gen = generator.recursive_algorithm()
for grid in recursive_gen:
    if animation:
        # your function to display the grid (current maze generated)
        pass
```

### SOLUTION

Output the information given is saved in generator.pairs
```python
print(f"Configuration information: {generator.pairs}")
```
Output the path in string format: "NESW"
```python
print(f"Solution path in string format: {generator.path_str}")
```
Output the path in list format: "0123"
```python
print(f"Solution path in list format: {generator.path}")
```
Output the maze it self is saved in the generator.maze.maze
```python
print("Final complete maze:")
for row in generator.maze.maze:
    print(row)
```
