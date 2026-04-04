from typing import Any, List, Dict, Optional, Union
# Dict[str, Union[str, int, float]]

class ReadConfig:
    """Read the Config file."""
    
    def __init__(self, file) -> None:
        self.file = open(file)
        self.lines = self.file.readlines()
        self.file.close()
        self.pairs = self.key_values()

    def key_values(self) -> Dict[str, Any]:
        """Asign all the keys to the respective value and returns an dictionary.
        Ignores the lines started with '#'."""
        pairs = {}
        for l in self.lines:
            if l[0] != '#':
                l = l.split('=')
                pairs[l[0]] = l[1][:-1]
        if "SEED" not in pairs:
            pairs['SEED'] = None #timestamp
        return pairs
    
    def validate_pairs(self) -> bool:
        """Validade and transform the values if they are correct.
        If not returns error messages.
        Falta usar Exceptions!"""
        msg = '' # posso acrescentar indice para numerar erros
        keys = ['WIDTH', 'HEIGHT', 'ENTRY', 'EXIT', 'OUTPUT_FILE', 'PERFECT']
        for k in keys:
            if k not in self.pairs:
                msg += f"ERROR: {k} is mandatory! - try in capitalize\n"
        for k in ['WIDTH', 'HEIGHT']:
            try:
                self.pairs[k] = int(self.pairs[k])
                if k == 'WIDTH' and self.pairs[k] < 7:
                    msg += 'The WIDTH must be at least 7.\n'
                if k == 'HEIGHT' and self.pairs[k] < 5:
                    msg += 'The HEIGHT must be at least 5.\n'
            except ValueError:
                msg += f"Please define a number for {k}\n"
            except Exception as e:
                msg += 'Some\n'
                print("ANOTHER ERROR", e)
        if msg != '':
            print(msg)
            return False
        for k in ['ENTRY', 'EXIT']:
            try:
                self.pairs[k] = self.pairs[k].split(',')
                self.pairs[k] = tuple([int(self.pairs[k][0]), int(self.pairs[k][1])])
            except ValueError:
                msg += f"Please define valid numbers for {k}\n"
            except Exception as e:
                msg += 'Some\n'
                print("ANOTHER ERROR 1", e)
            if self.pairs[k][0] <= 0 or self.pairs[k][0] > self.pairs['WIDTH']:
                msg += f"Please put valid coordinates for {k}: 0 < {self.pairs[k][0]} < WIDTH!\n"
            if self.pairs[k][1] <= 0 or self.pairs[k][1] > self.pairs['HEIGHT']:
                msg += f"Please put valid coordinates for {k}: 0 < {self.pairs[k][1]} < HEIGHT!\n"
            # testar, talvez possa ser == 0 ou == limite
        if self.pairs['ENTRY'] == self.pairs['EXIT']:
            msg += "The entry and exit must not be on top!"
        if msg != '':
            print(msg)
            return False
        if self.pairs['PERFECT'] in ['True', 'False']:
            if self.pairs['PERFECT'] == 'True':
                self.pairs['PERFECT'] = True
            else:
                self.pairs['PERFECT'] = False
        else:
            msg += 'PERFECT must be True or False\n'
        if self.pairs['OUTPUT_FILE'] != 'maze.txt':
            msg += 'Define a valid OUTPUT_FILE\n'
        if msg != '':
            print(msg)
            return False
        else:
            msg += 'ALL GOOD!!!'
        return True
    
    def return_configs(self) -> Optional[Dict[str, Any]]:
        """If the validate is true return the configs in a dictionary"""
        if self.validate_pairs():
            return self.pairs
        return None
     

if __name__ == "__main__":
    pairs = ReadConfig("config.txt").return_configs()
    print(pairs)