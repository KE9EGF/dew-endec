from json import dump, load
from re import fullmatch

try:
    with open("alert-info.json", "r") as file:
        ALERT_INFO = load(file)
    EVENT_CODES = ALERT_INFO["EVENT_CODES"]
    ORIGINATORS = ALERT_INFO["ORIGINATORS"]

    with open("src/fips-us.json", "r") as file:
        FIPS_US = load(file)
    
    with open("src/fips-ca.json", "r") as file:
        FIPS_CA = load(file)
except FileNotFoundError:
    pass  # cry about it


def clear(title=None):
    # This just clears the terminal screen with a title (optional)
    print("\033[2J\033[H", end="")
    if title:
        print(f"{title}\n")


def decode_same(header):
    header = (
        header.strip().replace(" ", "").replace("+", "-").removesuffix("-").split("-")
    )
    try:
        header_validation = [
            len(header) in range(7, 38),
            header[0] == "ZCZC",
            header[1] in ORIGINATORS,
            header[2] in EVENT_CODES,
            all(len(code) == 6 and code.isdecimal() for code in header[3:-3]),
            len(header[-3]) == 4 and header[-3].isdecimal(),
            len(header[-2]) == 7 and header[-2].isdecimal(),
            len(header[-1]) <= 8 and bool(fullmatch(r"[A-Z0-9/]+", header[-1])),
        ]
    except IndexError:
        return None

    if all(header_validation):
        return {
            "originator": header[1],
            "event": header[2],
            "fips_codes": header[3:-3],
            "purge_time": header[-3],
            "issue_time": header[-2],
            "callsign": header[-1],
        }


def write_json(input, file="config.json"):
    with open(file, "w+") as output:
        dump(input, output, indent=4)
