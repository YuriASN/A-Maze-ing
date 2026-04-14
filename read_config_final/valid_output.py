from typing import Any, Dict


class OutputFile:
    def __init__(self, pairs: Dict[str, Any]) -> None:
        self.pairs = pairs
        self.file_name = pairs['OUTPUT_FILE']

    def open_and_write(self, maze: list[list[int]], path: str) -> None:
        """Create the empty file and writes everything."""
        self.file = open(self.file_name, "w")
        hexa = '0123456789ABCDEF'
        for row in maze:
            for cell in row:
                if cell > 31:
                    cell -=32 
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
