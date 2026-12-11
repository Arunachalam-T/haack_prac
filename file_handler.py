
import json

def read_input(filename):
    with open(filename, "r") as file:
        data = json.load(file)
    return data


def write_output(filename, result):
    with open(filename, "w") as file:
        json.dump(result, file, indent=2)
