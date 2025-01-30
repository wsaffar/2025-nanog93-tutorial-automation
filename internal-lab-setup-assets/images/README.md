# Network Device Images

This folder is intended to contain images used by emulated network devices in ContainerLab.

The images are not included in the git repository for obvious reasons.
- Licensing
- Size

But... if you happen to have the Cisco XRd image from CCO, here are some notes.

## Cisco XRd Control Plane

1. Retrieve control plane version of XRd from Cisco: https://software.cisco.com/download/home/286331236/type/280805694

2. Move it into the `images/` folder in this repository on your lab VM.

3. You may need to extract the image with something like `tar -xvzf xrd-control-plane-container-x86.7.11.1.tgz`

4. Load it into docker and tag it locally with `docker load -i xrd-control-plane-container-x64.dockerv1.tgz`

5. Note the image name in the output, probably something like "xrd-control-plane:7.11.1"
  ```
  $ sudo docker load -i xrd-control-plane-container-x64.dockerv1.tgz
  826e1dd2a198: Loading layer [==================================================>]   1.32GB/1.32GB
  Loaded image: ios-xr/xrd-control-plane:7.11.1
  ```

6. Update the workshop.clab.yml.j2 Jinja template at the top of this repository to use the image wherever you please. For instance, like so:
  ```
  topology:
    kinds:
      cisco_xrd:
        image: ios-xr/xrd-control-plane:7.11.1
  ```

7. You are ready to generate and load your lab!