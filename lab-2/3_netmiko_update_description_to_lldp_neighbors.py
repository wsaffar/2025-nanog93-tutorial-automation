# pip install --user textfsm
# pip install --user netmiko
import json
from netmiko import Netmiko

username = "clab"
password = "clab@123"
device_type = "ios_xr"
hosts = ["172.16.x.2", "172.16.x.3", "172.16.x.4"]  # TODO
command_to_run = "show lldp neighbors detail"  # TODO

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

    # We know that the output looks like this:
    # OUTPUT HERE
