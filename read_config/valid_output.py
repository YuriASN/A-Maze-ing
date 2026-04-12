from typing import Any, Dict


class OutputFile:
    def __init__(self, pairs: Dict[str, Any]):
        self.pairs = pairs
        self.file_name = pairs['OUTPUT_FILE']

    def open_and_write(self, maze: list[list[int]], path: str):
        self.file = open(self.file_name, "w")
        hexa = '0123456789ABCDEF'
        for row in maze:
            for cell in row:
                self.file.write(str(hexa[cell - 16]))
            self.file.write("\n")
        self.file.write("\n")
        self.file.write(str(self.pairs['ENTRY']))
        self.file.write("\n")
        self.file.write(str(self.pairs['EXIT']))
        self.file.write("\n")
        self.file.write(path)
        self.file.write("\n")
        self.file.close()