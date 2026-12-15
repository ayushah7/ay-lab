#!/usr/bin/env python3
"""
Merge per-site AVD digital twin topology files into a single ACT topology file.
Adds CVP and generic (AVD jump host) nodes.
"""

import yaml
from pathlib import Path

TOPOLOGY_FILES = [
    "digital_twin/documentation/fabric/DC1_FABRIC-topology.yml",
    "digital_twin/documentation/fabric/DC2_FABRIC-topology.yml",
    "digital_twin/documentation/fabric/CAMPUS_FABRIC-topology.yml",
]

OUTPUT_FILE = "AY-LAB-topology.yml"

# Host devices for end-to-end testing (not managed by AVD, just in ACT)
HOST_NODES = [
    {"name": "dc1-host1", "ip_addr": "192.168.0.34", "neighbors": [
        {"neighborDevice": "dc1-leaf1", "neighborPort": "Ethernet11", "port": "Ethernet1"},
        {"neighborDevice": "dc1-leaf2", "neighborPort": "Ethernet11", "port": "Ethernet2"},
    ]},
    {"name": "dc1-host2", "ip_addr": "192.168.0.35", "neighbors": [
        {"neighborDevice": "dc1-leaf3", "neighborPort": "Ethernet12", "port": "Ethernet1"},
        {"neighborDevice": "dc1-leaf4", "neighborPort": "Ethernet12", "port": "Ethernet2"},
    ]},
    {"name": "dc2-host1", "ip_addr": "192.168.0.36", "neighbors": [
        {"neighborDevice": "dc2-leaf1", "neighborPort": "Ethernet11", "port": "Ethernet1"},
        {"neighborDevice": "dc2-leaf2", "neighborPort": "Ethernet11", "port": "Ethernet2"},
    ]},
    {"name": "dc2-host2", "ip_addr": "192.168.0.37", "neighbors": [
        {"neighborDevice": "dc2-leaf3", "neighborPort": "Ethernet12", "port": "Ethernet1"},
        {"neighborDevice": "dc2-leaf4", "neighborPort": "Ethernet12", "port": "Ethernet2"},
    ]},
    {"name": "campus-host1", "ip_addr": "192.168.0.38", "neighbors": [
        {"neighborDevice": "campus-leaf1", "neighborPort": "Ethernet11", "port": "Ethernet1"},
        {"neighborDevice": "campus-leaf2", "neighborPort": "Ethernet11", "port": "Ethernet2"},
    ]},
    {"name": "campus-host2", "ip_addr": "192.168.0.39", "neighbors": [
        {"neighborDevice": "campus-leaf3", "neighborPort": "Ethernet12", "port": "Ethernet1"},
        {"neighborDevice": "campus-leaf4", "neighborPort": "Ethernet12", "port": "Ethernet2"},
    ]},
]

# DCI links cross fabrics — AVD doesn't include these in per-fabric topology files
DCI_LINKS = [
    # DC1 borders <-> DC2 leafs
    ("dc1-bord1", "Ethernet1", "dc2-leaf1", "Ethernet7"),
    ("dc1-bord1", "Ethernet2", "dc2-leaf2", "Ethernet7"),
    ("dc1-bord2", "Ethernet3", "dc2-leaf1", "Ethernet8"),
    ("dc1-bord2", "Ethernet4", "dc2-leaf2", "Ethernet8"),
    # DC1 borders <-> Campus spines
    ("dc1-bord1", "Ethernet5", "campus-spine1", "Ethernet10"),
    ("dc1-bord1", "Ethernet6", "campus-spine2", "Ethernet10"),
    ("dc1-bord2", "Ethernet7", "campus-spine1", "Ethernet11"),
    ("dc1-bord2", "Ethernet8", "campus-spine2", "Ethernet11"),
]

GLOBAL_CONFIG = """veos:
    # Define the global vEOS node parameters
    username: cvpadmin
    password: cvp123!
    version: 4.34.5M

generic:
  password: ansible
  username: ansible
  version: ubuntu-2204-lts

cvp:
  # Define the global CVP node parameters
  username: root
  password: cvproot
  version: 2026.2.3
  instance: singlenode

nodes:
  # Define individual node parameters
  #   - Parameters here will override global parameters
"""


def main():
    base = Path(__file__).parent
    all_nodes = []
    all_links = []

    for topo_file in TOPOLOGY_FILES:
        path = base / topo_file
        if not path.exists():
            print(f"Warning: {topo_file} not found, skipping")
            continue

        with open(path) as f:
            data = yaml.safe_load(f)

        if data.get("nodes"):
            all_nodes.extend(data["nodes"])
        if data.get("links"):
            all_links.extend(data["links"])

    # Build neighbor map from links
    neighbor_map = {}
    for link in all_links:
        conn = link.get("connection", [])
        if len(conn) == 2:
            for i, endpoint in enumerate(conn):
                parts = endpoint.split(":")
                if len(parts) == 2:
                    name, port = parts
                    other = conn[1 - i]
                    other_parts = other.split(":")
                    if len(other_parts) == 2:
                        neighbor_name, neighbor_port = other_parts
                        if name not in neighbor_map:
                            neighbor_map[name] = []
                        neighbor_map[name].append({
                            "neighborDevice": neighbor_name,
                            "neighborPort": neighbor_port,
                            "port": port,
                        })

    # Add host-to-switch links
    for host in HOST_NODES:
        for n in host.get("neighbors", []):
            switch_name = n["neighborDevice"]
            if switch_name not in neighbor_map:
                neighbor_map[switch_name] = []
            neighbor_map[switch_name].append({
                "neighborDevice": host["name"],
                "neighborPort": n["port"],
                "port": n["neighborPort"],
            })

    # Add DCI cross-fabric links
    for node_a, port_a, node_b, port_b in DCI_LINKS:
        if node_a not in neighbor_map:
            neighbor_map[node_a] = []
        if node_b not in neighbor_map:
            neighbor_map[node_b] = []
        neighbor_map[node_a].append({
            "neighborDevice": node_b,
            "neighborPort": port_b,
            "port": port_a,
        })
        neighbor_map[node_b].append({
            "neighborDevice": node_a,
            "neighborPort": port_a,
            "port": port_b,
        })

    with open(base / OUTPUT_FILE, "w") as f:
        f.write(GLOBAL_CONFIG)

        # Write switch nodes
        for node_entry in all_nodes:
            for name, attrs in node_entry.items():
                ip = attrs.get("ip_addr", "").replace("/24", "")
                f.write(f"  - {name}:\n")
                f.write(f"      ip_addr: {ip}\n")
                f.write(f"      node_type: veos\n")
                f.write(f"      internet_access: true\n")

                neighbors = neighbor_map.get(name, [])
                if neighbors:
                    f.write(f"      neighbors:\n")
                    for n in neighbors:
                        f.write(f"        - neighborDevice: {n['neighborDevice']}\n")
                        f.write(f"          neighborPort: {n['neighborPort']}\n")
                        f.write(f"          port: {n['port']}\n")
                f.write("\n")

        # Host devices
        for host in HOST_NODES:
            f.write(f"  - {host['name']}:\n")
            f.write(f"      ip_addr: {host['ip_addr']}\n")
            f.write(f"      node_type: veos\n")
            f.write(f"      internet_access: true\n")
            if host.get("neighbors"):
                f.write(f"      neighbors:\n")
                for n in host["neighbors"]:
                    f.write(f"        - neighborDevice: {n['neighborDevice']}\n")
                    f.write(f"          neighborPort: {n['neighborPort']}\n")
                    f.write(f"          port: {n['port']}\n")
            f.write("\n")

        # CVP node
        f.write("  - cvp:\n")
        f.write("      ip_addr: 192.168.0.5\n")
        f.write("      node_type: cvp\n")
        f.write("      auto_configuration: true\n")
        f.write("      instance_type: xlarge\n\n")

        # AVD jump host
        f.write("  - AVD:\n")
        f.write("      ip_addr: 192.168.0.6\n")
        f.write("      node_type: generic\n")
        f.write("      instance_type: xlarge\n")

    total_switches = len(all_nodes)
    total_hosts = len(HOST_NODES)
    print(f"ACT topology file generated: {OUTPUT_FILE}")
    print(f"  Switches: {total_switches}")
    print(f"  Hosts: {total_hosts}")
    print(f"  Infra: cvp, AVD")
    print(f"  Total: {total_switches + total_hosts + 2} nodes")


if __name__ == "__main__":
    main()
