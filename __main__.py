"""A Python Pulumi program"""

from dotenv import load_dotenv
load_dotenv()
import pulumi
import pulumi_proxmoxve as proxmoxve

# to get better we could search for the mgmt vlan, its bridge and choose an address in it. I'm not doing it as of now.

container_resource = proxmoxve.ct.Container(
        "vpn.hs.lc_container",
        node_name="home",
        description="vpn for admin access",
        disk={ "datastore_id" : "local-lvm", "size" : 8},
        clone={ "vm_id":"999"},
        initialization={
            "hostname": "vpn.hs.lc",
            "ip_configs": [{
                "ipv4": {
                    "address": "10.0.12.10/24",
                    "gateway": "10.0.12.1",
                    }
                }],
            },
        network_interfaces=[{
            "name": "eth0",
            "bridge": "vmbr12",
            "enabled": True,
            "firewall": False,
            "mtu": 9000,
            },
            {
            "name": "tun",
            "enabled": True,
            "firewall": False,
            "mtu": 1350,
            }],
        protection=False,
        start_on_boot=True,
        started=True,
        startup={ "up_delay" : 30})
