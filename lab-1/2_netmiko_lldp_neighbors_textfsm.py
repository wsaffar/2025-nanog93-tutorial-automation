# pip install --user textfsm
# pip install --user netmiko
import json
from netmiko import Netmiko

username = "fill me in!"  # TODO
password = "fill me in!"  # TODO
device_type = "fill me in!"  # TODO
hosts = ["172.16.x.2", "172.16.x.3", "172.16.x.4"]  # TODO
command_to_run = "show lldp neighbors detail"

for host in hosts:
    # Create a variable that represents an SSH connection to our router.
    connection = Netmiko(
        username=username,
        password=password,
        device_type=device_type,
        ip=host,
    )

    # Send a command to the router, and get back the output "dictionaried" by textfsm.
    textfsm_output = connection.send_command(command_to_run, use_textfsm=True)

    print(f"### This is the TextFSM output from {host}: ###")
    print(textfsm_output)
    print("\n")  # Add extra space between our outputs for each host

    print(
        f"### This is the TextFSM output from {host}, but JSON-formatted to be prettier: ###"
    )
    print(json.dumps(textfsm_output, indent=4))  # indent for readability
    print("\n")  # Add extra space between our outputs for each host

    connection.disconnect()
