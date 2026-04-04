import read_input

if __name__ == "__main__":
    pairs = read_input.ReadConfig("Config.txt").return_configs()
    print(pairs)