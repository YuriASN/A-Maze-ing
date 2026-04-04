import read_input

if __name__ == "__main__":
    pairs = read_input.ReadConfig("config.txt").return_configs()
    print(pairs)