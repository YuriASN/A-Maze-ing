*This project has been created as part of the 42 curriculum by vaalexan, ysantos-.*

## Description

**A-Maze-ing** is a Python-based maze generator that creates perfect mazes using advanced algorithms (Wilson's algorithm combined with recursive backtracking). The project generates mazes from configuration files, validates the output, and provides both ASCII terminal visualization and graphical display using the MiniLibX library.

### Key Features
- Random maze generation with seed support for reproducibility
- Perfect maze generation (single path between entry and exit)
- Configuration file-based system for maze customization
- ASCII terminal rendering with interactive controls
- Hexadecimal output format for maze storage
- Automatic pathfinding from entry to exit
- Special "42" pattern embedded in every maze
- Multiple display modes and color options
- Modular, reusable code structure

---

## Instructions

### Installation & Setup - ---------------------------------------MELHORAR !!!

```bash
# Clone the repository
git clone https://github.com/vaalexan/A-Maze-ing.git
cd A-Maze-ing/read_config_final

# Install dependencies
make install

# Build (if using reusable package)
python -m pip install wheel twine
python setup.py sdist bdist_wheel
```

### Running the Program

```bash
# Standard execution
python3 a_maze_ing.py config.txt

# Using Makefile
make run

# Debug mode
make debug

# Clean temporary files
make clean

# Run linting checks
make lint    # Basic checks (flake8 + mypy)
make lint-strict  # Strict checks
```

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

# Entry and exit points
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
pip install mazegen-1.0.0-py3-none-any.whl

# Or build from source
python setup.py sdist bdist_wheel
pip install dist/mazegen-1.0.0-py3-none-any.whl
```

#### Basic Usage Example

```python
from mazegen import MazeGenerator
from mazegen.algoritms import AlgorithmWilson, AlgorithmRecursive
from mazegen.create_maze import Maze

# Initialize maze generator
generator = MazeGenerator()

# Create empty maze
maze = Maze(width=20, height=15)
maze.create_42()

# Generate path using Wilson's algorithm
wilson = AlgorithmWilson(
    grid=maze.maze,
    entry=(0, 0),
    exit=(19, 14),
    seed="42"
)
path = wilson.first_path(animated=False)

# Complete maze with recursive backtracking
recursive = AlgorithmRecursive(
    grid=maze.maze,
    entry=(0, 0),
    exit=(19, 14),
    seed="42",
    path=wilson.path
)
complete_maze = recursive.create_all_maze(animated=False)

# Access solution
print(f"Solution path: {recursive.path_str}")  # e.g., "EESSWWN..."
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

| Name | Login | Role | Responsibilities |
|------|-------|------|------------------|
| Vasco Jorge Alexandre | vaalexan | Core Developer | Maze algorithms, configuration parsing |
| Yuri Augusto Santos Nunes | ysantos- | Lead Developer | Initial architecture, MLX display |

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
- [MiniLibX Library](https://github.com/42Paris/minilibx-linux)

### AI Usage in This Project

**GitHub Copilot** was used strategically for:

1. **Documentation** (40%)
   - Generated docstrings (reviewed and validated by team)
   - Wrote comprehensive README sections

2. **Instalactiom** (x%) ------------------------------------------MELHORAR!!!!!
   - some 
5. **Clarify doubts**
   - Bit operations and manipulation
   - Instalation of dependencies
   - Import class

**Important**: All AI-generated code was reviewed, tested, and validated by the human developers before integration. We understand the algorithm logic completely and can explain all design decisions.

---

## License

This project is part of the 42 curriculum and follows the school's academic honor code.

---


**Last Updated**: April 2026  
**Version**: 2.1  
**Status**: ✅ Complete & Production-Ready
