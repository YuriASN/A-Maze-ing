import random

if __name__ == "__main__":
    for i in range(10):
        r = random.randint(0, 3)
        print(r, 2**r)
