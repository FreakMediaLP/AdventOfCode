def read_lines(path="input.txt"):
    with open(path) as file:
        return file.readlines()


def read():
    with open("input.txt") as file:
        return file.read()
