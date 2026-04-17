"""Output maze data to file in hexadecimal format.

This module handles writing maze data, solution paths, and metadata
to an output file using hexadecimal encoding for maze cells.
"""

from typing import Any, Dict


class OutputFile:
    """Write maze data to output file in hexadecimal format.
    
    Converts maze grid data and solution path to the required output format:
    - Each maze cell as hexadecimal digit encoding wall configuration
    - Entry and exit coordinates
    - Complete solution path as direction sequence
    
    Attributes:
        pairs (Dict[str, Any]): Configuration parameters including OUTPUT_FILE.
        file_name (str): Path to the output file.
    """
    
    def __init__(self, pairs: Dict[str, Any]) -> None:
        """Initialize OutputFile with configuration parameters.
        
        Args:
            pairs (Dict[str, Any]): Configuration dictionary containing OUTPUT_FILE path.
        """
        self.pairs = pairs
        self.file_name = pairs['OUTPUT_FILE']

    def open_and_write(self, maze: list[list[int]], path: str) -> None:
        """Write complete maze data to output file.
        
        Outputs the maze in required format:
        1. Maze cells as hexadecimal digits (one per line, row by row)
        2. Empty line separator
        3. Entry coordinates (x,y format)
        4. Exit coordinates (x,y format)
        5. Solution path as direction characters (N/S/E/W)
        
        Args:
            maze (list[list[int]]): 2D maze grid with cell wall configurations.
            path (str): Solution path as string of directions (N/S/E/W).
        """
        self.file = open(self.file_name, "w")
        hexa = '0123456789ABCDEF'
        for row in maze:
            for cell in row:
                if cell > 31:
                    cell -= 32
                self.file.write(str(hexa[cell - 16]))
            self.file.write("\n")
        self.file.write("\n")
        entry_0 = str(self.pairs['ENTRY'][0])
        entry_1 = str(self.pairs['ENTRY'][1])
        self.file.write(entry_0 + ',' + entry_1 + "\n")
        exit_0 = str(self.pairs['EXIT'][0])
        exit_1 = str(self.pairs['EXIT'][1])
        self.file.write(exit_0 + ',' + exit_1 + "\n")
        self.file.write(path)
        self.file.write("\n")
        self.file.close()
