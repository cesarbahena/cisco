#!/usr/bin/env python3
"""Day 1: First automated connection to a Cisco IOS-XE device."""

from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoTimeoutException,
    NetmikoAuthenticationException,
)

DEVICE = {
    "device_type": "cisco_xe",
    "host": "10.10.20.48",       # Update with sandbox IP
    "username": "developer",      # Update with sandbox credentials
    "password": "C1sco12345",     # Update with sandbox credentials
    "port": 22,
}

SHOW_COMMANDS = [
    "show version",
    "show ip interface brief",
    "show ip route",
]


def connect_and_collect(device: dict, commands: list[str]) -> dict:
    """Connect to device, run commands, return results dict."""
    results = {}
    connection = ConnectHandler(**device)
    for cmd in commands:
        results[cmd] = connection.send_command(cmd)
    connection.disconnect()
    return results


def save_output(results: dict, filename: str) -> None:
    """Save command outputs to a file."""
    with open(filename, "w") as f:
        for cmd, output in results.items():
            f.write(f"{'=' * 60}\n")
            f.write(f">>> {cmd}\n")
            f.write(f"{'=' * 60}\n")
            f.write(output + "\n\n")


# TODO(human): Implement this function.
# It receives the device dict and the exception that occurred.
# It should print a useful message and return True to retry or False to give up.
# Think about: what's different about a timeout vs auth failure?
# Should you retry both? How many times?
def handle_connection_error(device: dict, error: Exception) -> bool:
    pass


def main():
    print(f"Connecting to {DEVICE['host']}...")

    attempt = 1
    max_attempts = 3

    while attempt <= max_attempts:
        try:
            results = connect_and_collect(DEVICE, SHOW_COMMANDS)
            break
        except (NetmikoTimeoutException, NetmikoAuthenticationException) as e:
            should_retry = handle_connection_error(DEVICE, e)
            if should_retry and attempt < max_attempts:
                attempt += 1
                continue
            else:
                print("Giving up.")
                return
        except Exception as e:
            print(f"Unexpected error: {e}")
            return

    output_file = "labs/day1-first-connection.txt"
    save_output(results, output_file)
    print(f"\nOutput saved to {output_file}")
    print(f"Collected {len(results)} command outputs.")


if __name__ == "__main__":
    main()
