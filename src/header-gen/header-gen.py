import datetime as dt
import json
import sys
import time
from random import choice as random_choice
from re import fullmatch

from main import clear

# Loading JSON stuff
with open("alert-info.json", "r") as file:
    ALERT_INFO = json.load(file)

EVENT_CODES = ALERT_INFO["EVENT_CODES"]
ORIGINATORS = ALERT_INFO["ORIGINATORS"]

# The good stuff
try:
    while True:
        clear("HEADER-GEN")
        print("""        1. Encode a Header
        2. Decode a Header
        3. Validate Event Code/View Event Desc. 
        4. Generate Preset Mock Tests
        5. Exit      
        """)
        choice = input("==> ")
        if choice == "1":
            title = "SAME HEADER ENCODING - "
            while True:
                clear(title + "ORIGINATOR SELECTION")
                print("Choose an originator.")
                print("""
                Valid originators:
                PEP - Primary Entry Point System (federal government)
                CIV - Civil Authorities (e.g. state/local emergency mgmt.)
                WXR - National Weather Service
                EAS - EAS Participant (broadcast station/cable system)
                    """)
                org = input("==> ").upper()
                if org not in ORIGINATORS:
                    print("Enter a valid originator.")
                    time.sleep(1)
                    continue
                print(f"{org} is selected.")
                time.sleep(1)
                break
            while True:
                clear(title + "EVENT SELECTION")
                print(
                    "Choose an event code, or enter 'rand' for a random event. (e.g. TOR, SVR, CAE, etc.)"
                )
                event_type = input("==> ").upper()
                if event_type == "RAND":
                    event_type = random_choice(list(EVENT_CODES))
                    break
                elif event_type not in EVENT_CODES:
                    print("Enter a valid event code.")
                    time.sleep(1)
                    continue
                break
            print(f"{event_type} ({EVENT_CODES[event_type][0]}) is selected.")
            time.sleep(1)
            while True:
                clear(title + "FIPS CODE ENTRY")
                print(
                    "Enter up to 31 desired 6-digit FIPS codes (PSSCCC) for the alert.\n"
                    "You may also separate the codes by commas to add multiple.\n"
                    "Duplicates will automatically be removed."
                )
                alert_fips_codes = input("==> ").replace(" ", "")
                if not "".join(alert_fips_codes.split(",")).isdecimal() or any(
                    len(code) != 6 for code in alert_fips_codes.split(",")
                ):
                    print("Enter (a) valid 6-digit FIPS code(s).")
                    time.sleep(1)
                    continue
                elif len(alert_fips_codes.split(",")) > 31:
                    print("More than 31 codes have been entered. Please try again.")
                    time.sleep(1)
                    continue
                alert_fips_codes = list(set(alert_fips_codes.split(",")))
                print(
                    "\nThe following FIPS codes have been entered:\n"
                    f"{', '.join(alert_fips_codes).removesuffix(',')}\n"
                )
                time.sleep(2)
                break
            while True:
                clear(title + "PURGE TIME ENTRY")
                print(
                    "Enter an alert purge time in the format of HHMM. Conform to the guidelines below for realism."
                )
                print("""
                < 1 hour:    15 minute increments
                1 - 6 hours: 30 minute increments
                > 6 hours:   1 hour increments
                      """)
                purge_time = input("==> ").strip()
                if not purge_time.isdecimal() or len(purge_time) != 4:
                    print("Enter a valid purge time (HHMM).")
                    time.sleep(1)
                    continue
                print(
                    f"A purge time of {purge_time[0:2:]}:{purge_time[2::]} has been selected."
                )
                time.sleep(1)
                break
            while True:
                clear(title + "ISSUE TIME ENTRY")
                print(
                    "Enter a time of issuance in the format of JJJHHMM.\n"
                    "JJJ represents the ordinal day of the year from 1 to 365 (366 in a leap year).\n"
                    "HHMM is in Universal Time Coordination (UTC).\n"
                    "Enter nothing to use the current date and time."
                )
                issue_time = input("==> ").strip()
                if len(issue_time) == 0:
                    now = dt.datetime.now(dt.UTC)
                    issue_time = now.strftime("%j%H%M")
                    print(
                        f"\nAn issue time of {now.strftime('%j-%H:%M')} has been selected."
                    )
                    time.sleep(1)
                    break
                elif (
                    not issue_time.isdecimal()
                    or len(issue_time) != 7
                    or int(issue_time[0:3:]) > 366
                    or int(issue_time[3:5:]) > 23
                    or int(issue_time[5::]) > 59
                ):
                    print(
                        "\nEnter a valid ordinal date, hour, and minute of issuance.\n"
                        "Make sure that the JJJ portion has leading zeros! (e.g. 1 becomes 001)"
                    )
                    time.sleep(1)
                    continue
                print(
                    f"\nAn issue time of {issue_time[0:3:]}-{issue_time[3:5:]}:{issue_time[5::]} has been selected."
                )
                time.sleep(1)
                break
            while True:
                clear(title + "CALLSIGN ENTRY")
                print(
                    "Enter an issuer callsign up to 8 characters long."
                    "Dashes will be replaced with slashes.\n"
                    "Examples: WTSP/TV   KLOX/NWS   KSHE/FM   IND/ISP   IPAWS"
                )
                issuer_callsign = input("==> ").upper().replace("-", "/").strip()
                if len(issuer_callsign) > 8:
                    print("Enter an issuer callsign up to 8 characters long.")
                    time.sleep(1)
                    continue
                print(f"The issuer callsign {issuer_callsign} has been entered.")
                time.sleep(1)
                break
            clear(title + "COMPLETED")
            print(
                "Your SAME Header:\n"
                f"ZCZC-{org}-{event_type}-{'-'.join(alert_fips_codes)}+{purge_time}-{issue_time}-{issuer_callsign}-\n\n"
            )
            input("Press enter to exit.")
        elif choice == "2":
            while True:
                clear("SAME HEADER DECODING - HEADER ENTRY")
                print(
                    "Input a valid SAME header.\n\n"
                    "Example: ZCZC-CIV-CAE-018000+0600-0921450-IND/ISP-"
                )
                header = (
                    input("==> ")
                    .strip()
                    .replace(" ", "")
                    .replace("+", "-")
                    .removesuffix("-")
                    .split("-")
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
                    print(
                        "\nInvalid header. Ensure that your header is properly structured."
                    )
                    time.sleep(1)
                    continue
                if all(header_validation):
                    clear("SAME HEADER DECODING - HEADER DETAILS")
                    print(f"""                         Originator: {header[1]}
                         Event:      {header[2]}
                         FIPS Codes: {", ".join(header[3:-3])}
                         Purge Time: {int(header[-3][0:2:])} hours and {int(header[-3][2::])} minutes
                         Issue Time: {dt.datetime.strptime(header[-2][0:3:], "%j").strftime("%m-%d")} at {header[-2][3:5]}:{header[-2][5::]} UTC
                         Callsign:   {header[-1]}
                         """)
                    input("Press enter to exit")
                    break
                else:
                    print(
                        "\nInvalid header. Ensure that your header is properly structured."
                    )
                    time.sleep(1)
                    continue
        elif choice == "3":
            while True:
                clear("EVENT VALIDATION - EVENT ENTRY")
                print(
                    "Enter a 3-letter event code. (e.g. TOR, SVR, CAE)\n"
                    "Enter nothing to exit."
                )
                event_to_validate = input("==> ").upper()
                if event_to_validate in EVENT_CODES:
                    print(
                        f"{event_to_validate} is a {EVENT_CODES[event_to_validate][0]}\n"
                        "\nWould you like to see a short description of this event? (Y/n)"
                    )
                    desc_confirm = input("==> ").upper().strip()
                    if desc_confirm == "N":
                        continue
                    elif desc_confirm in ("Y", ""):
                        clear(
                            f"EVENT DESCRIPTION - {EVENT_CODES[event_to_validate][0]}"
                        )
                        print(EVENT_CODES[event_to_validate][1])
                        input("\nPress enter to exit")
                        break
                elif len(event_to_validate) == 0:
                    break
                else:
                    print(f"{event_to_validate} is not a valid event code.")
                    time.sleep(1)
        elif choice == "5":
            clear()
            sys.exit()
        else:
            print("Select a valid option.")
            time.sleep(1)
except KeyboardInterrupt:
    clear()
    sys.exit()
