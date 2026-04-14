from typing import Any, Dict


class ReadConfig:
    """Read the configurations file, validates the input giving helpfull
    error messages, and return a dictionary with all the keys assigned to
    the values in a good format.
    HEIGTH, WIDTH as an int.
    ENTRY AND EXIT as tupples.
    PERFECT as a boolean.
    SEED as an int or if empty as "".
    DISPLAY and OUTPUT_FILE as str."""

    def __init__(self, file) -> None:
        self.file = open(file)
        self.lines = self.file.readlines()
        self.file.close()
        self.pairs = self.key_values()

    def key_values(self) -> Dict[str, Any]:
        """Asign all the keys to the respective value
        and returns an dictionary.
        Ignores the lines started with '#'.
        All lines must end with \n"""
        pairs = {}
        for line in self.lines:
            if line[0] != '#':
                line = line.split('=')
                try:
                    pairs[line[0]] = line[1][:-1]
                except IndexError:
                    pairs[line[0][:-1]] = None
        if "SEED" not in pairs:
            pairs['SEED'] = ""
        if "DISPLAY" not in pairs:
            pairs['DISPLAY'] = "ascii"
        if "ALGORITHM" not in pairs:
            pairs['ALGORITHM'] = 'both'
        keys = ['WIDTH', 'HEIGHT', 'ENTRY', 'EXIT', 'OUTPUT_FILE', 'PERFECT']
        for k in keys:
            if k not in pairs:
                raise Exception(f"ERROR: {k} is mandatory! "
                                + "- try in capitalize")
        if len(pairs) > 8:
            for p in pairs:
                if p not in keys and p not in ['SEED', 'DISPLAY', 'ALGORITHM']:
                    raise Exception("ERROR: to many keys! - "
                                    + f"'{p}' is not a valid key")
        return pairs

    def check_42(self) -> list[str]:
        """Check if entry or exit falls in the 42 pattern."""
        inside = []
        i = 0
        j = 0
        if self.pairs['WIDTH'] == 8:
            i = 1
        if self.pairs['HEIGHT'] == 6:
            j = 1
        w = self.pairs['WIDTH'] // 2 - i
        h = self.pairs['HEIGHT'] // 2 - j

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
        """Validade and transform the values if they are correct."""
        # assim ou ponho a dar todos os erros existentes??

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
            if not (0 <= self.pairs[k][1] < self.pairs['HEIGHT']):
                raise Exception(f"Please put valid coordinates for {k}: "
                                + f"0 <= {self.pairs[k][1]} < HEIGHT!")
            if not (0 <= self.pairs[k][0] < self.pairs['WIDTH']):
                raise Exception(f"Please put valid coordinates for {k}: "
                                + f"0 <= {self.pairs[k][0]} < WIDTH!")
            # por valor em vez de WIDTH / HEIGHT
        if self.pairs['ENTRY'] == self.pairs['EXIT']:
            raise Exception("The entry and exit must not be the same!")
        if self.check_42() != []:
            raise Exception(f"The {self.check_42()} falls inside 42 pattern")
        if self.pairs['PERFECT'] in ['True', 'False']:
            if self.pairs['PERFECT'] == 'True':
                self.pairs['PERFECT'] = True
            else:
                self.pairs['PERFECT'] = False
        else:
            raise Exception('PERFECT must be True or False')
        if not self.pairs['OUTPUT_FILE'].endswith(".txt"):
            raise Exception('Define a valid OUTPUT_FILE')
        if self.pairs['SEED'] != "":
            try:
                int(self.pairs['SEED'])
            except ValueError:
                raise Exception('Value for SEED must be an integer!')
        if self.pairs['DISPLAY'] not in ['ascii', 'mlx']:
            raise Exception("Display must be 'ascii' or 'mlx'")
        if self.pairs['ALGORITHM'] not in ['both', 'recursive']:
            raise Exception("ALGORITHM must be 'both' or 'recursive'")
        return True

    def return_configs(self) -> Dict[str, Any]:
        """If the validate is true return the configs in a dictionary"""
        if self.validate_and_assign_pairs():
            return self.pairs
        return {}
