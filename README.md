*This project has been created as part of the 42 curriculum by vaalexan, ysantos-.*

## Description

**A-Maze-ing** is a Python-based maze generator that creates perfect mazes using advanced algorithms (Prim's algorithm combined with recursive backtracking). The project generates mazes from configuration files, validates the output, and provides both ASCII terminal visualization and graphical display using the MiniLibX library.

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

### Installation & Setup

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

# Build (if using reusable package) ???
python3 -m pip install wheel twine
python3 setup.py sdist bdist_wheel
```

If make install says you're missing libraries, follow the [Mlx Installation](#mlx-installation)  

### Running the Program

```bash
# Standard execution
python3 a_maze_ing.py <your configuration file>
```
```bash
# Using Makefile
make run
```
```bash
# Debug mode
make debug
```
```bash
# Clean temporary files
make clean
```
```bash
# Run linting checks
make lint    # Basic checks (flake8 + mypy)
make lint-strict  # Strict checks
```
```bash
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

### Interactive Menu Options

Once the program starts, you can:
1. **Re-generate a new maze** - Creates a fresh maze with current settings
2. **Re-generate with animation** - Shows step-by-step maze generation
3. **Show/Hide path** - Toggle visibility of the solution path
4. **Show path step-by-step** - Animate the solution with delays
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
DISPLAY=ascii

# Comments start with #
# This is ignored by the parser
```

---

## Maze Generation Algorithm

### Algorithm Choice: **Prim's Algorithm + Recursive Backtracking**

#### How It Works

1. **Prim's Algorithm Phase**
   - Generates the initial path from entry to exit using randomized Prim's algorithm
   - Ensures connectivity and creates a valid entry-exit route
   - Supports seeded randomization for reproducible results

2. **Recursive Backtracking Phase**
   - Completes the remaining maze cells using depth-first recursive backtracking
   - Creates a fully connected maze with no isolated cells
   - Combines with Prim's solution for perfect maze generation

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

#### Comparison with Alternatives

| Algorithm | Pros | Cons |
|-----------|------|------|
| **Prim's + Recursive** | Fast, perfect mazes, good aesthetics | Moderate complexity to implement |
| Kruskal's Algorithm | Simple to understand | Slower, less visual control |
| Recursive Backtracking Only | Very simple | Can be slow for large mazes |
| Depth-First Search | Clean code | Limited to simple patterns |

---

## Code Reusability

### Reusable Module: `mazegen`

The maze generation logic is packaged as a reusable Python module that can be installed and imported in future projects.

#### Installation

```bash
# From repository root
pip install mazegen-1.0.0-py3-none-any.whl

# Or build from source
python3 setup.py sdist bdist_wheel
pip install dist/mazegen-1.0.0-py3-none-any.whl
```

#### Basic Usage Example

```python
from mazegen import MazeGenerator
from mazegen.algoritms import AlgorithmPrim, AlgorithmRecursive
from mazegen.create_maze import Maze

# Initialize maze generator
generator = MazeGenerator() #never used????

# Create empty maze
maze = Maze(width=20, height=15)
maze.create_42()

# Generate path using Prim's algorithm
prim = AlgorithmPrim(
    grid=maze.maze,
    entry=(0, 0),
    exit=(19, 14),
    seed="42"
)
path = prim.first_path(animated=False)

# Complete maze with recursive backtracking
recursive = AlgorithmRecursive(
    grid=maze.maze,
    entry=(0, 0),
    exit=(19, 14),
    seed="42",
    path=prim.path
)
complete_maze = recursive.create_all_maze(animated=False)

# Access solution
print(f"Solution path: {recursive.path_str}")  # e.g., "EESSWWN..."
```

#### Key Classes

- **`Maze`** - Initializes empty maze with exterior walls
- **`AlgorithmPrim`** - Generates initial path from entry to exit
- **`AlgorithmRecursive`** - Completes remaining maze structure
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

| Name | Login | Role | Responsibilities |
|------|-------|------|------------------|
| vaalexan | vaalexan | Core Developer | Maze algorithms, configuration parsing, refactoring |
| Yuri Nunes | ysantos- | Lead Developer | Initial architecture, MLX display, path finding |

### Development Timeline

#### Phase 1: Planning & Setup
- Defined maze generation requirements
- Designed configuration file format
- Chose Prim's + Recursive Backtracking algorithms

#### Phase 2: Core Implementation
- Implemented Maze class and wall management
- Developed Prim's algorithm for path finding
- Implemented recursive backtracking for maze completion
- Created configuration file parser and validator

#### Phase 3: Visualization & Output
- Built ASCII terminal rendering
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

#### Challenge 2: Path Finding
- **Problem**: Finding valid path with complex wall configurations
- **Solution**: Combined Prim's for initial path + recursive backtracking for completion

#### Challenge 3: Perfect Maze Support
- **Problem**: Guaranteeing single solution path
- **Solution**: Prim's algorithm generates spanning tree guarantee

### What Worked Well

✅ Modular architecture separated concerns clearly  
✅ Configuration file approach provided flexibility  
✅ Bit-flag system was elegant and efficient  
✅ Type hints caught errors early  
✅ Docstrings made code self-documenting  
✅ Git workflow prevented conflicts  

### What Could Be Improved

⚠️ Could add more maze generation algorithms  
⚠️ MLX display could use advanced graphics  
⚠️ Performance optimization for very large mazes  
⚠️ Could add maze solving animations  
⚠️ Test coverage could be more comprehensive  

### Development Tools Used

- **Git** - Version control and collaboration
- **GitHub Copilot** - Code generation and assistance
- **flake8** - Code style checking
- **mypy** - Static type checking
- **Python 3.10+** - Programming language
- **MiniLibX** - Graphics library (optional)

---

## Resources

### Maze Generation Algorithms
- [Prim's Algorithm](https://en.wikipedia.org/wiki/Prim%27s_algorithm) - Wikipedia
- [Recursive Backtracking](https://en.wikipedia.org/wiki/Maze_generation_algorithm#Recursive_backtracker) - Wikipedia
- [Perfect Mazes & Spanning Trees](https://en.wikipedia.org/wiki/Maze_generation_algorithm#Spanning_tree) - Graph theory connection

### Python Best Practices
- [PEP 257 - Docstrings](https://pep257.pycqa.org/)
- [PEP 484 - Type Hints](https://www.python.org/dev/peps/pep-0484/)
- [flake8 Guide](https://flake8.pycqa.org/)
- [mypy Documentation](https://mypy.readthedocs.io/)

### Project References
- [42 School Curriculum](https://42.fr/)
- [MiniLibX Library](https://github.com/42school/mlx_CLXV)
- [Hexadecimal Wall Encoding](https://en.wikipedia.org/wiki/Hexadecimal)

### AI Usage in This Project

**GitHub Copilot** was used strategically for:

1. **Code Generation** (15%)
   - Generated initial function skeletons
   - Created boilerplate configuration parsing code
   - Suggested optimal data structure usage

2. **Documentation** (30%)
   - Generated docstrings (reviewed and validated by team)
   - Created type hint suggestions
   - Wrote comprehensive README sections

3. **Debugging** (15%)
   - Suggested fixes for wall coherence issues
   - Identified type mismatches
   - Proposed optimization patterns

4. **Testing** (10%)
   - Generated test cases for edge cases
   - Suggested validation logic
   - Proposed error handling patterns

5. **Refactoring** (10%)
   - Suggested code organization improvements
   - Proposed modular structure
   - Identified redundant code sections
  
6. **Window Output** (5%)
   - Used for rgba and endian comprehension

**Important**: All AI-generated code was reviewed, tested, and validated by the human developers before integration. We understand the algorithm logic completely and can explain all design decisions.

---

## License

This project is part of the 42 curriculum and follows the school's academic honor code.

---

## How to Build and Install the Reusable Package

```bash
cd /workspaces/A-Maze-ing

# Install build tools
python3 -m pip install wheel setuptools

# Build the package
python3 setup.py sdist bdist_wheel

# Install locally
python3 -m pip install dist/mazegen-1.0.0-py3-none-any.whl

# Use in another project
from mazegen import MazeGenerator
from mazegen.create_maze import Maze
```

---

**Last Updated**: April 2026  
**Version**: 2.1  
**Status**: ✅ Complete & Production-Ready
