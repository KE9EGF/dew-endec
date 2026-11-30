from json import dump


def clear(title=None):
    # This just clears the terminal output
    print("\033[2J\033[H", end="")
    if title:
        print(f"{title}\n")


def write_json(input, file="config.json"):
    with open(file, "w+") as output:
        dump(input, output, indent=4)
