import os
from netmiko import Netmiko

TEST_INTERFACE = "int mgmtEth0/RP0/CPU0/0"  # Guaranteed to exist in our XRd
XRD_LAB_IPS = os.environ.get("XRD_LAB_IPS")  # Fed in by Makefile

# Lab access creds
USERNAME = "clab"
PASSWORD = "clab@123"
DEVICE_TYPE = "cisco_xr"

# Re-used constants for testing
CMD_SHOW_DESCRIPTION = f"show run {TEST_INTERFACE} | i description"
TEST_DESCRIPTION = "Management Interface"

success = set()
failure = set()


def test_show_version(connection):
    seek = "Cisco IOS XR Software"
    output = connection.send_command("show version")
    try:
        assert seek in output
    except AssertionError:
        print(
            f"FAILED: Show version does not have expected string '{seek}'. Output: {output}"
        )
        failure.add(connection.host)
    else:
        success.add(connection.host)


def test_configure_description(connection):
    # Note: If any description existed before, it will be blanked out
    connection.send_config_set(
        [TEST_INTERFACE, f"description {TEST_DESCRIPTION}", "commit"]
    )
    new_desc = (
        connection.send_command(CMD_SHOW_DESCRIPTION).splitlines()[2].strip()
    )  # skip newline and timestamp

    # Verify
    try:
        assert new_desc.strip() == f"description {TEST_DESCRIPTION}"
    except AssertionError:
        print(
            f"FAILED: '{new_desc}' on router does not match 'description {TEST_DESCRIPTION}'!"
        )
        failure.add(connection.host)
    else:
        connection.send_config_set(
            [TEST_INTERFACE, "no description", "commit"]
        )  # revert
        success.add(connection.host)


lab_ips = XRD_LAB_IPS.split()

for ip in lab_ips:
    # Create a variable that represents an SSH connection to our router.
    connection = Netmiko(
        username=USERNAME, password=PASSWORD, device_type=DEVICE_TYPE, ip=ip
    )
    print(f"Testing 'show version' for lab {ip}...")
    test_show_version(connection)

    print(f"Testing basic description configuration change for lab {ip}...")
    test_configure_description(connection)

print(f"{len(success)} Succeeded")
print(f"{len(failure)} Failed")
for host in failure:
    print(host)
print("Complete!")
