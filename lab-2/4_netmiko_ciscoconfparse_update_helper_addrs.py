# pip install --user netmiko
from netmiko import Netmiko
from ciscoconfparse import CiscoConfParse

username = "clab"
password = "clab@123"
device_type = "cisco_xr"
hosts = ["172.16.x.2", "172.16.x.3", "172.16.x.4"]  # TODO
old_ip_helper = "fill me in!"  # TODO
target_ip_helper = "fill me in!"  # TODO

for host in hosts:
    # Create a variable that represents an SSH connection to our router.
    connection = Netmiko(
        username=username, password=password, device_type=device_type, ip=host
    )

    # Get the output for "show run". This will be raw and unformatted.
    raw_config = connection.send_command("show run")

    # Turn this giant singular string of output into a list of lines and give it to CiscoConfParse.
    parser = CiscoConfParse(config=raw_config.split("\n"), ignore_blank_lines=False)

    for intf in parser.find_objects("^interface .*"):
        # Get the interface name.
        intf_name = intf.text

        # Give us nice messages
        print(f"Inspecting {intf_name} on {host}...")

        # Retrieve the helper address, if it exists.
        helper_address_line = intf.re_search_children(f"^ ipv4 helper-address .* {old_ip_helper}")
        if not helper_address_line:
            # Nothing to see here! Skip.
            # Only configure our new IP helper on the interface if the old one existed.
            continue
        else:
            print(f"Found old IP helper!: {intf.text}")

        # Variable `helper_address_line` is a list of all matching lines.
        # We know Cisco won't have duplicate lines, so we can always assume it is the first
        # in the list.
        raw_config_line = helper_address_line[0].text

        # We only need the last "word" in the line, which is the IP address.
        ip = raw_config_line.split()[-1]

        commands = [
            intf_name,
            f"no ipv4 helper-address {ip}",
            f"ipv4 helper-address {target_ip_helper}",
            "commit"
        ]
        # Let's observe:
        print(f"Before:{connection.send_command(f'show run {intf_name}')}\n")
        connection.send_config_set(commands)
        print(f"After:{connection.send_command(f'show run {intf_name}')}")

    connection.disconnect()

print("Done!")
