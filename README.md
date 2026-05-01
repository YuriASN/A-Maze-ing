*This project has been created as part of the 42 curriculum by vaalexan, ysantos-.*

## Description

**A-Maze-ing** is a Python-based maze generator that creates perfect mazes using advanced algorithms (Wilson's algorithm combined with recursive backtracking). The project generates mazes from configuration files, validates the output, and provides both ASCII terminal visualization and graphical display using the MiniLibX library.

### Key Features
- Random maze generation with seed support for reproducibility
- Perfect maze generation (single path between entry and exit)
- Configuration file-based system for maze customization
- ASCII terminal or window rendering with interactive controls
- Different color options and display of the creation of the maze and path
- Hexadecimal output format for maze storage
- Automatic pathfinding from entry to exit
- Special "42" pattern embedded in every maze
- Modular, reusable code structure

---

## Instructions

### Installation & Setup - ---------------------------------------MELHORAR !!!

Is recommended to make the installation on a python virtual enviroment, as dependencies will be installed. The creation and usage of a virtual enviroment is described below.

```bash
# Clone the repository
git clone https://github.com/vaalexan/a-maze-ing.git
cd a-maze-ing

#Create the virtual enviroment
python3 -m venv venv

#Activate the enviroment
source ./venv/bin/activate

# Install dependencies
make install
```

If make install says you're missing libraries, follow the [Mlx Installation](#mlx-installation)  

### Running the Program

```bash
# Standard execution
python3 a_maze_ing.py <your configuration file>

# Using Makefile
make run

# Debug mode
make debug

# Clean temporary files
make clean

# Run linting checks
make lint    # Basic checks (flake8 + mypy)
make lint-strict  # Strict checks

#Deactivate the enviroment
deactivate
```

### Mlx Installation

The mlx library has some dependencies that has to be installed with `apt`.  
We will need the following programs:

```bash
sudo apt install -y make
sudo apt install -y clang
sudo apt install -y python3
sudo apt install -y python3-pip
sudo apt install -y python3-venv
```

Download the school's [git repo](https://github.com/42school/mlx_CLXV) and run `./config` to check the libraries that you're missing.  
Just copy the one that you need from the list bellow and install it.

```bash
sudo apt install -y libvulkan-dev
sudo apt install -y libxcb-keysyms1-dev
sudo apt install -y libbsd-dev
sudo apt install -y zlib1g-dev
```
The wheel (.whl) provided on this project (/dependencies) is for Ubuntu 24 LTS. In case you use a different OS, follow the (README)[https://github.com/42school/mlx_CLXV/blob/main/README.md] instructions and replace the project's wheel with the one created.

### Interactive Menu Options

Once the program starts, you can:
1. **Re-generate a new maze** - Creates a fresh maze with current settings
2. **Re-generate with animation** - Shows step-by-step maze generation
3. **Show/Hide path** - Toggle visibility of the solution path
4. **Show path step-by-step** - Animate the solution path with delays
5. **Rotate maze colors** - Cycle through different color schemes
6. **Quit** - Exit the program

---

## Configuration File Format

The configuration file must be in `KEY=VALUE` format, one pair per line.

### Mandatory Keys

| Key | Description | Example | Type |
|-----|-------------|---------|------|
| `WIDTH` | Maze width (cells) | `WIDTH=20` | int (≥8) |
| `HEIGHT` | Maze height (cells) | `HEIGHT=15` | int (≥6) |
| `ENTRY` | Entry coordinates (x,y) | `ENTRY=0,0` | tuple |
| `EXIT` | Exit coordinates (x,y) | `EXIT=19,14` | tuple |
| `OUTPUT_FILE` | Output file name | `OUTPUT_FILE=maze.txt` | string |
| `PERFECT` | Perfect maze? | `PERFECT=True` | bool |

### Optional Keys

| Key | Description | Default | Values |
|-----|-------------|---------|--------|
| `SEED` | Random seed | "" (random) | integer or empty |
| `ALGORITHM` | Generation method | "both" | "both", "recursive" |
| `DISPLAY` | Display mode | "ascii" | "ascii", "mlx" |

### Example Configuration

```ini
# Maze dimensions
WIDTH=20
HEIGHT=15

# Entry and exit points (collumn, line)
ENTRY=0,0
EXIT=19,14

# Output file
OUTPUT_FILE=maze.txt

# Perfect maze (single solution path)
PERFECT=True

# Optional: Seed for reproducibility
SEED=42

# Optional: Algorithm selection
ALGORITHM=recursive

# Optional: Display mode
DISPLAY=mlx

#Display in 'random' colors or 'cicle' in between white and lime
COLORS=random

# Comments start with #
# This is ignored by the parser
```

---

## Maze Generation Algorithm

### Algorithm Choice: **Wilson's Algorithm + Recursive Backtracking**

#### How It Works

1. **Wilson's Algorithm Phase**
   - Generates the initial path from entry to exit using randomized Wilson's algorithm
   - Ensures connectivity and creates a valid entry-exit route
   - Supports seeded randomization for reproducible results

2. **Recursive Backtracking Phase**
   - Completes the remaining maze cells using depth-first recursive backtracking
   - Creates a fully connected maze with no isolated cells
   - Combines with Wilson's solution for perfect maze generation

#### Why This Algorithm?

✅ **Advantages**
- **Guaranteed Solution**: Always finds a path from entry to exit
- **Perfect Mazes**: Can generate mazes with exactly one solution path
- **Efficiency**: Completes in O(n) time where n is number of cells
- **Reproducibility**: Supports seeded random generation
- **Visual Quality**: Creates aesthetically pleasing mazes with balanced passages
- **Modularity**: Can be adapted for different maze layouts

✅ **Performance**
- Single-pass generation (no multiple iterations needed)
- Memory-efficient (operates directly on grid)
- Suitable for real-time generation and animation



---

## Code Reusability - ---------------------MELHORAR !!!

### Reusable Module: `mazegen`

The maze generation logic is packaged as a reusable Python module that can be installed and imported in future projects.

#### Installation

```bash
# From repository root
pip install mazegen-***.whl

# Or build from source
python3 -m build
pip install dist/mazegen-***.whl
```

#### Basic Usage Example

```python
from mazegen import MazeGenerator

# Initialize maze generator
generator = MazeGenerator() #never used????

# Create a empty maze with the 42 pattern on the center
maze.create_42()

# Generate path from entry to exit using Wilson's algorithm (optional)
wilson_gen = generator.wilson_algorithm()
for grid in wilson_gen:
   if animation:
      # your function to display the grid (current maze generated)
      pass

# Fully create or finish the wilson's maze with recursive backtracking
recursive_gen = generator.recursive_algorithm()
for grid in recursive_gen:
    if animation:
        # your function to display the grid (current maze generated)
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

#### Key Classes

- **`Maze`** - Initializes empty maze with exterior walls
- **`AlgorithmWilson`** - Generates initial path from entry to exit
- **`AlgorithmRecursive`** - Generates or completes remaining maze structure
- **`ReadConfig`** - Parses and validates configuration files
- **`OutputFile`** - Writes maze to hexadecimal format

#### Reusable Components

- ✅ `create_maze.py` - Maze data structure (fully reusable)
- ✅ `algoritms.py` - Core algorithms (fully reusable)
- ✅ `read_input.py` - Config parsing (easily adaptable)
- ⚠️ `print_ascii.py` - Display logic (modular, reusable)
- ⚠️ `a_maze_ing.py` - Main orchestration (project-specific)

---

## Team & Project Management

### Team Members

| Name | User | Role | Responsibilities |
|------|-------|------|------------------|
| Vasco Jorge Alexandre | vaalexan | Core Developer | Maze algorithms, configuration parsing, refactoring |
| Yuri Nunes | ysantos- | Lead Developer | Initial architecture, MLX display, path finding |

### Development Timeline

#### Phase 1: Planning & Setup
- Defined maze generation requirements
- Designed configuration file format
- Chose Wilson's + Recursive Backtracking algorithms

#### Phase 2: Core Implementation
- Built ASCII terminal rendering in a simple format
- Implemented Maze class and wall management
- Developed Wilson's algorithm for path finding
- Implemented recursive backtracking for maze completion
- Created configuration file parser and validator

#### Phase 3: Visualization & Output
- Imporve ASCII terminal rendering to include new options
- Implemented hexadecimal output format
- Added MLX graphical display support
- Created interactive menu system

#### Phase 4: Refinement & Documentation
- Added comprehensive docstrings (PEP 257)
- Implemented type hints (mypy compatible)
- Created reusable package structure
- Added user-facing documentation

### Challenges & Solutions

#### Challenge 1: Valid Maze Generation
- **Problem**: Ensuring neighboring cells have coherent walls
- **Solution**: Implemented bit-flag wall system with synchronized updates

#### Challenge 2: Path Finding and Saving
- **Problem**: Finding valid path with complex wall configurations, and save in a safe variable
- **Solution**: Combined Wilson's for initial path + recursive backtracking for completion, ensuring that the path was not overwrite


#### Challenge 3: Dependencies and Import
- **Problem**: Guaranteeing that the program runs in a close enviroment and that it can be imported
- **Solution**: -----------------------------------------------SOLUTION

### What Worked Well

✅ Modular architecture separated concerns clearly  
✅ Configuration file approach provided flexibility  
✅ Bit-flag system was elegant and efficient  
✅ Type hints caught errors early  
✅ Docstrings made code self-documenting  
✅ Git workflow prevented conflicts  

### What Could Be Improved

⚠️ Could add more maze generation algorithms  
⚠️ Performance optimization for very large mazes  

### Development Tools Used

- **Git** - Version control and collaboration
- **GitHub Copilot** - DocStrings and READMe file
- **flake8** - Code style checking
- **mypy** - Static type checking
- **Python 3.10+** - Programming language
- **MiniLibX** - Graphics library
---

## Resources ------------------------------------  MELHORAR!!!

### Maze Generation Algorithms
- [explanatory video](https://youtu.be/4L7BDRmH4cM?t=82) - Youtube

### Python Best Practices
- [PEP 257 - Docstrings](https://peps.python.org/pep-0257/)

### Project References
- [42 School Curriculum](https://42.fr/)
- [MiniLibX Library](https://github.com/42school/mlx_CLXV)

### AI Usage in This Project

**GitHub Copilot** was used strategically for:

1. **Documentation** (40%)
   - Generated docstrings (reviewed and validated by team)
   - Made README sections more comprehensive

2. **Instalactiom** (x%) ------------------------------------------MELHORAR!!!!!
   - some 

3. **Clarify doubts**
   - Bit operations and manipulation
   - Instalation of dependencies
   - Import class
   - RGBA and endian comprehension

**Important**: All AI-generated code was reviewed, tested, and validated by the human developers before integration. We understand the algorithm logic completely and can explain all design decisions.

---

## License

This project is part of the 42 curriculum and follows the school's academic honor code.

---


**Last Updated**: April 2026  
**Version**: 2.1  
**Status**: ✅ Complete & Production-Ready
