from typing import Any, Dict

class ReadConfig:
    """Read the Config file."""
    
    def __init__(self, file) -> None:
        self.file = open(file)
        self.lines = self.file.readlines()
        self.file.close()
        self.pairs = self.key_values()

    def key_values(self) -> Dict[str, Any]:
        """Asign all the keys to the respective value and returns an dictionary.
        Ignores the lines started with '#'.
        All lines must end with \n"""
        pairs = {}
        for l in self.lines:
            if l[0] != '#':
                l = l.split('=')
                try:
                    pairs[l[0]] = l[1][:-1]
                except IndexError:
                    pairs[l[0][:-1]] = None
        if "SEED" not in pairs:
            pairs['SEED'] = None
        if "DISPLAY" not in pairs:
            pairs['DISPLAY'] = "ascii"
        keys = ['WIDTH', 'HEIGHT', 'ENTRY', 'EXIT', 'OUTPUT_FILE', 'PERFECT']
        for k in keys:
            if k not in pairs:
                raise Exception(f"ERROR: {k} is mandatory! - try in capitalize")
        if len(pairs) > 7:
            for p in pairs:
                if p not in keys and p not in ['SEED', 'DISPLAY']:
                    raise Exception(f"ERROR: to many keys! - '{p}' is not a valid key")
        return pairs

    def validate_and_assign_pairs(self) -> bool:
        """Validade and transform the values if they are correct."""
        # assim ou ponho a dar todos os erros existentes??

        for k in ['WIDTH', 'HEIGHT']:
            try:
                self.pairs[k] = int(self.pairs[k])
                if k == 'WIDTH' and self.pairs[k] < 7:
                    raise Exception('The WIDTH must be at least 7.')
                if k == 'HEIGHT' and self.pairs[k] < 5:
                    raise Exception('The HEIGHT must be at least 5.')
            except ValueError:
                raise Exception(f"Please define a number for {k}")
        for k in ['ENTRY', 'EXIT']:
            try:
                self.pairs[k] = self.pairs[k].split(',')
                self.pairs[k] = tuple([int(self.pairs[k][0]), int(self.pairs[k][1])])
            except ValueError:
                raise Exception(f"Please define valid numbers for {k}")
            if self.pairs[k][0] <= 0 or self.pairs[k][0] > self.pairs['HEIGHT']:
                raise Exception(f"Please put valid coordinates for {k}: 0 <= {self.pairs[k][0]} < HEIGHT!")
            if self.pairs[k][1] <= 0 or self.pairs[k][1] > self.pairs['WIDTH']:
                raise Exception(f"Please put valid coordinates for {k}: 0 <= {self.pairs[k][1]} < WIDTH!")
            # por valor em vez de WIDTH / HEIGHT
        if self.pairs['ENTRY'] == self.pairs['EXIT']:
            raise Exception(f"The entry and exit must not be on top!")
        if self.pairs['PERFECT'] in ['True', 'False']:
            if self.pairs['PERFECT'] == 'True':
                self.pairs['PERFECT'] = True
            else:
                self.pairs['PERFECT'] = False
        else:
            raise Exception('PERFECT must be True or False')
        if self.pairs['OUTPUT_FILE'].endswith(".txt") != True:
            raise Exception('Define a valid OUTPUT_FILE')
        return True
    
    def return_configs(self) -> Dict[str, Any]:
        """If the validate is true return the configs in a dictionary"""
        if self.validate_and_assign_pairs():
            return self.pairs
        return {}
