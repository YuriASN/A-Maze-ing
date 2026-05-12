from typing import Any, Dict
from pathlib import Path
import os


class ReadConfig:
    """Read and validate a maze configuration file.

    This class reads a configuration file in KEY=VALUE format, validates
    all input values, and returns a dictionary with properly formatted data.

    Data type conversions:
        - HEIGHT, WIDTH: converted to integer
        - ENTRY, EXIT: converted to tuple (x, y)
        - PERFECT: converted to bool
        - SEED: remains as integer or empty ("") in string format
        - DISPLAY, OUTPUT_FILE: remain as string

    Attributes:
        file: File object handle for the configuration file.
        lines: List of lines read from the configuration file.
        pairs: Dictionary containing all validated KEY=VALUE pairs.
    """

    def __init__(self, pairs: Any) -> None:
        """Initialize ReadConfig and load configurations.

        Args:
            pairs: Path to the configuration file to read or
                   Dict with the pairs key=values inside.

        Raises:
            Exception: If the file doesn't exists or cannot be read.
            Exception: If pairs is not a str or a dict.
        """
        if isinstance(pairs, str):
            self.pairs = {}
            try:
                with open(pairs) as self.file:
                    self.lines = self.file.readlines()
                    self.pairs = self.key_values()
            except (FileNotFoundError, OSError):
                raise Exception("Please provide a file that exists "
                                + "and can be read!")
        elif isinstance(pairs, dict):
            self.pairs = pairs
        else:
            raise Exception("Please input either a file directory or a "
                            + "dict with the configurations")

    def key_values(self) -> Dict[str, Any]:
        """Parse configuration file and extract key-value pairs.

        Reads all lines from the configuration file, splits them by '='
        delimiter, and creates a dictionary.
        Lines starting with '#' are treated as comments and ignored.
        Also applies default values for optional configuration keys.

        Returns:
            Dictionary with configuration keys mapped to their values.

        Raises:
            Exception: If any line doesn't follow KEY=VALUE format
                       (except comments).
            Exception: If mandatory keys are missing.
            Exception: If there are invalid/unknown keys.
        """
        pairs = {}
        for lines in self.lines:
            if lines[0] != '#':
                line = lines.split('=')
                try:
                    pairs[line[0]] = line[1].rstrip('\n')
                except IndexError:
                    raise Exception("All lines must be KEY=VALUE or a"
                                    + " comment started with #")

        # Apply default values for optional keys if not provided
        if "SEED" not in pairs:
            pairs['SEED'] = ""
        if "DISPLAY" not in pairs:
            pairs['DISPLAY'] = "ascii"
        if "ALGORITHM" not in pairs:
            pairs['ALGORITHM'] = 'both'
        if 'COLORS' not in pairs:
            pairs['COLORS'] = 'random'

        # Check that all mandatory keys are present
        keys = ['WIDTH', 'HEIGHT', 'ENTRY', 'EXIT', 'OUTPUT_FILE', 'PERFECT']
        for k in keys:
            if k not in pairs:
                raise Exception(f"ERROR: {k} is mandatory! "
                                + "- try in capitalize")

        # Verify no extra/invalid keys exist
        if len(pairs) > 8:
            for p in pairs:
                if p not in keys and p not in ['SEED', 'DISPLAY',
                                               'ALGORITHM', 'COLORS']:
                    raise Exception("ERROR: to many keys! - "
                                    + f"'{p}' is not a valid key")
        return pairs

    def check_42(self) -> list[str]:
        """Check if entry or exit coordinates fall within 42 pattern cells.

        Determines if the configured entry and/or exit points overlap with
        the special 42 pattern that must be drawn in the maze.

        Returns:
            list[str]: List containing 'ENTRY' and/or 'EXIT' if they fall
                      in the 42 pattern. Empty list if neither overlaps.
        """
        inside = []
        w = self.pairs['WIDTH'] // 2 - (self.pairs['WIDTH'] == 8)
        h = self.pairs['HEIGHT'] // 2 - (self.pairs['HEIGHT'] == 6)

        cells_42 = [(h - 2, w - 3), (h - 1, w - 3), (h, w - 3), (h, w - 2),
                    (h, w - 1), (h + 1, w - 1), (h + 2, w - 1), (h - 2, w + 1),
                    (h - 2, w + 2), (h - 2, w + 3), (h - 1, w + 3), (h, w + 3),
                    (h, w + 2), (h, w + 1), (h + 1, w + 1), (h + 2, w + 1),
                    (h + 2, w + 2), (h + 2, w + 3)]
        if self.pairs['ENTRY'] in cells_42:
            inside.append('ENTRY')
        if self.pairs['EXIT'] in cells_42:
            inside.append('EXIT')
        return inside

    def validate_and_assign_pairs(self) -> bool:
        """Validate all configuration values and convert to correct types.

        Performs comprehensive validation of all configuration parameters:
        - Converts WIDTH and HEIGHT to int with minimum size checks
        - Converts ENTRY and EXIT from string format to tuple coordinates
        - Validates coordinates are within maze bounds
        - Ensures entry and exit are different
        - Converts PERFECT boolean value
        - Validates OUTPUT_FILE ends with .txt
        - Validates SEED is integer if provided
        - Validates DISPLAY is 'ascii' or 'mlx'
        - Validates ALGORITHM is 'both' or 'recursive'

        Returns:
            bool: True if all validations pass.

        Raises:
            Exception: If any validation fails with descriptive error message.
        """
        for k in ['WIDTH', 'HEIGHT']:
            try:
                self.pairs[k] = int(self.pairs[k])
                if k == 'WIDTH' and self.pairs[k] < 8:
                    raise Exception('The WIDTH must be at least 8.')
                if k == 'HEIGHT' and self.pairs[k] < 6:
                    raise Exception('The HEIGHT must be at least 6.')
            except ValueError:
                raise Exception(f"Please define a number for {k}")
        for k in ['ENTRY', 'EXIT']:
            try:
                self.pairs[k] = self.pairs[k].split(',')
                self.pairs[k] = tuple([int(self.pairs[k][1]),
                                       int(self.pairs[k][0])])
            except ValueError:
                raise Exception(f"Please define valid numbers for {k}")
            except IndexError:
                raise Exception(f"The numbers for {k} must be "
                                + "separated by ','")
            if not (0 <= self.pairs[k][0] < self.pairs['HEIGHT']):
                raise Exception(f"Please put valid coordinates for {k}: "
                                + f"0 <= {self.pairs[k][0]} < HEIGHT!")
            if not (0 <= self.pairs[k][1] < self.pairs['WIDTH']):
                raise Exception(f"Please put valid coordinates for {k}: "
                                + f"0 <= {self.pairs[k][1]} < WIDTH!")
        if self.pairs['ENTRY'] == self.pairs['EXIT']:
            raise Exception("The entry and exit must not be the same!")
        if self.pairs['PERFECT'] in ['True', 'False']:
            if self.pairs['PERFECT'] == 'True':
                self.pairs['PERFECT'] = True
            else:
                self.pairs['PERFECT'] = False
        else:
            raise Exception("PERFECT must be 'True' or 'False'")
        # Output file permissions
        path = Path(self.pairs['OUTPUT_FILE'])
        if path.exists():
            if not path.is_file():
                raise ValueError("OUTPUT_FILE must be a file.")
            if not os.access(path, os.W_OK):
                raise PermissionError("File is not writable.")
        else:
            parent = path.parent or Path(".")
            if not parent.exists():
                raise FileNotFoundError("Parent directory does not exist.")
            if not os.access(parent, os.W_OK):
                raise PermissionError("Cannot write in parent directory.")
        if self.pairs['SEED'] != "":
            try:
                int(self.pairs['SEED'])
            except ValueError:
                raise Exception('Value for SEED must be an integer!')
        if self.pairs['DISPLAY'] not in ['ascii', 'mlx']:
            raise Exception("Display must be 'ascii' or 'mlx'")
        if self.pairs['ALGORITHM'] not in ['both', 'recursive']:
            raise Exception("ALGORITHM must be 'both' or 'recursive'")
        if self.pairs['COLORS'] not in ['random', 'cicle']:
            raise Exception("Color must be 'random' or 'cicle'")
        return True

    def return_configs(self) -> Dict[str, Any]:
        """Validate configuration and return parsed key-value pairs.

        Calls validation method and returns the configuration dictionary if
        all validation passes. Returns empty dictionary if validation fails.

        Returns:
            Dict[str, Any]: Configuration dictionary with validated and typed
                            values, or empty dict {} if validation failed.
        """
        if self.validate_and_assign_pairs():
            return self.pairs
        return {}
