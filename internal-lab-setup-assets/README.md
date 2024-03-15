NOTE: This folder contains assets that were used to deploy the Containerlab environment that hosts 30 labs used in this workshop. It is included in this repo for any curious minds.

# Prerequisites

The `internet2/getting_started` is used for the lab Ubuntu hosts and must be locally built via Docker.

To build locally, use `sudo docker build -t internet2/getting_started -f Containerfile .`

Images for emulated network devices must also be available. See ./images/README.md for more information.

# ContainerLab

You must tune host settings https://hmntsharma.github.io/cisco-xrd/base_setup/#clone-the-xrd-tools-repository

As of March 2024, for XRd 7.11.1, the following sysctl settings were appropriate based on the above guide:

```
# /etc/sysctl.conf
fs.inotify.max_user_instances=64000
fs.inotify.max_user_watches=64000
net.core.rmem_default=67108864
net.ipv4.udp_mem='1124736 10000000 67108864'
```

Set mgmt address in the config (instead of automatically assigning) as XRd has a bug and a container keeps its old address if it's been assigned a new address. containerlab is non-deterministic when assigning mgmt IPs.

Review the `Makefile` in `Getting_Started`

`make clab-install` to install containerlab
`make gen` to generate lab topologies based on `workshop.clab.yml.j2`. This currently creates 30 labs, set via `gen-topo.py`.  
`make deploy` to start up all 30 labs. This will take some time but should complete without error.  
`make destroy` to tear down all labs.  
`make inspect` to output lab info (this show local IPs, not port bindings)  
`make container` to build new lab container based on `Containerfile`  

You can also run `containerlab` commands directly but they need to be run as root or via `sudo`.

You can probably use the output of `sudo containerlab inspect -t workshop1.clab.yml -f json` to create something similar to the `containerlab inspect` table output that displays the port bindings. i.e., use this to generate workshop instructions.
