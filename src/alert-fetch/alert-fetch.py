# Packages my beloved
import json
import sys
import time

import httpx  # type: ignore

from src.main import clear, write_json

# Loading JSON stuff
with open("config.json", "r") as file:
    config = json.load(file)

# Variables and crap
CAR_API = "https://alerts.globaleas.org/api/v2/"
<<<<<<< HEAD
MONITORED = config["MONITORED"]
=======
MONITORED = config["monitored"]
>>>>>>> f7b7d27b84e53909f605277d1e4ee8a6dbbbb942


def show_alerts(alerts):
    for number, alert in enumerate(alerts, start=1):
        clear()
        print(f"""
        Alert #{number}
        Type:        {alert["type"]}
        Severity:    {alert["severity"]}
        Start Time:  {alert["startTime"]}
        End Time:    {alert["endTime"]}
        SAME Header: {alert["protocolHeader"]}
        Message:     {alert["translation"]}
        """)
        input("")
    print("No more alerts.")
    time.sleep(2)


# Main program
try:
    while True:
        # Getting active alerts
        r = httpx.get(CAR_API + "alerts/active")
        active_alerts = r.json()

        clear()
        alerts = []

        print("ALERT-FETCH\n")
        print("""
        1. Alerts from FIPS Codes
        2. All Active Alerts
        3. Add a FIPS Code
        4. Remove a FIPS Code
        5. Clear FIPS Codes
        6. Exit
        """)
        choice = input("==> ")
        if choice == "1":
            if len(active_alerts) == 0:
                print("No active alerts.")
                time.sleep(2)
                continue
            for alert in active_alerts:
                if any(code in MONITORED for code in alert["fipsCodes"]):
                    alerts.append(alert)
            clear()
            show_alerts(alerts)
        elif choice == "2":
            if len(active_alerts) == 0:
                print("No active alerts.")
                time.sleep(2)
                continue
            alerts = active_alerts
            clear()
            show_alerts(alerts)
        elif choice == "3":
            while True:
                clear()
                print("Enter one 6-digit FIPS code at a time. Enter nothing to exit.")
                code = input("==> ")
                if len(code) == 0:
                    break
                elif not code.isdecimal():
                    print("Please enter a 6-digit FIPS code.")
                    time.sleep(1)
                elif len(code) == 6:
                    if code not in MONITORED:
                        MONITORED.append(code)
                        write_json({"MONITORED": MONITORED})
                        print(f"FIPS code {code} has been added.")
                        time.sleep(1)
                    else:
                        print("That FIPS code is already being MONITORED.")
                        time.sleep(1)
                else:
                    print("Please enter a 6-digit FIPS code.")
                    time.sleep(1)
        elif choice == "4":
            while True:
                clear()
                if len(MONITORED) == 0:
                    print("No FIPS codes to remove")
                    time.sleep(1)
                    break
                print(
                    "Enter one 6-digit FIPS code to remove at a time. Enter nothing to exit."
                )
                code = input("==> ")
                if len(code) == 0:
                    break
                elif not code.isdecimal():
                    print("Please enter a 6-digit FIPS code to remove.")
                    time.sleep(1)
                elif len(code) == 6:
                    if code not in MONITORED:
                        print("That FIPS code is already unMONITORED.")
                        time.sleep(1)
                    else:
                        MONITORED.remove(code)
                        write_json({"MONITORED": MONITORED})
                        print(f"FIPS code {code} has been removed.")
                        time.sleep(1)
                else:
                    print("Please enter a 6-digit FIPS code.")
                    time.sleep(1)
        elif choice == "5":
            while True:
                clear()
                if len(MONITORED) == 0:
                    print("No FIPS codes to clear")
                    time.sleep(1)
                    break
                print("Are you sure you want to clear FIPS codes? (y/N)")
                fips_clear_confirm = input("==> ").upper()
                if fips_clear_confirm == "Y":
                    MONITORED = []
                    write_json({"MONITORED": MONITORED})
                    print("All FIPS codes cleared.")
                    time.sleep(1)
                    break
                elif fips_clear_confirm in ("N", ""):
                    break
                else:
                    pass
        elif choice == "6":
            clear()
            break
except KeyboardInterrupt:
    clear()
    sys.exit()
