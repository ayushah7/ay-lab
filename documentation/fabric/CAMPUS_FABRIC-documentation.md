# CAMPUS_FABRIC

## Table of Contents

- [Fabric Switches and Management IP](#fabric-switches-and-management-ip)
  - [Fabric Switches with inband Management IP](#fabric-switches-with-inband-management-ip)
- [Fabric Topology](#fabric-topology)
- [Fabric IP Allocation](#fabric-ip-allocation)
  - [Fabric Point-To-Point Links](#fabric-point-to-point-links)
  - [Point-To-Point Links Node Allocation](#point-to-point-links-node-allocation)
  - [Loopback Interfaces (BGP EVPN Peering)](#loopback-interfaces-bgp-evpn-peering)
  - [Loopback0 Interfaces Node Allocation](#loopback0-interfaces-node-allocation)
  - [VTEP Loopback VXLAN Tunnel Source Interfaces (VTEPs Only)](#vtep-loopback-vxlan-tunnel-source-interfaces-vteps-only)
  - [VTEP Loopback Node allocation](#vtep-loopback-node-allocation)

## Fabric Switches and Management IP

| POD | Type | Node | Management IP | Platform | Provisioned in CloudVision | Serial Number |
| --- | ---- | ---- | ------------- | -------- | -------------------------- | ------------- |
| CAMPUS_FABRIC | leaf | campus-leaf1 | 192.168.0.28/24 | 720XP-48Y6 | Provisioned | - |
| CAMPUS_FABRIC | leaf | campus-leaf2 | 192.168.0.29/24 | 720XP-48Y6 | Provisioned | - |
| CAMPUS_FABRIC | leaf | campus-leaf3 | 192.168.0.30/24 | 720XP-48Y6 | Provisioned | - |
| CAMPUS_FABRIC | leaf | campus-leaf4 | 192.168.0.31/24 | 720XP-48Y6 | Provisioned | - |
| CAMPUS_FABRIC | spine | campus-spine1 | 192.168.0.26/24 | 750-X3 | Provisioned | - |
| CAMPUS_FABRIC | spine | campus-spine2 | 192.168.0.27/24 | 750-X3 | Provisioned | - |

> Provision status is based on Ansible inventory declaration and do not represent real status from CloudVision.

### Fabric Switches with inband Management IP

| POD | Type | Node | Management IP | Inband Interface |
| --- | ---- | ---- | ------------- | ---------------- |

## Fabric Topology

| Type | Node | Node Interface | Peer Type | Peer Node | Peer Interface |
| ---- | ---- | -------------- | --------- | --------- | -------------- |
| leaf | campus-leaf1 | Ethernet49/1 | spine | campus-spine1 | Ethernet1 |
| leaf | campus-leaf1 | Ethernet50/1 | spine | campus-spine2 | Ethernet1 |
| leaf | campus-leaf1 | Ethernet55/1 | mlag_peer | campus-leaf2 | Ethernet55/1 |
| leaf | campus-leaf1 | Ethernet56/1 | mlag_peer | campus-leaf2 | Ethernet56/1 |
| leaf | campus-leaf2 | Ethernet49/1 | spine | campus-spine1 | Ethernet2 |
| leaf | campus-leaf2 | Ethernet50/1 | spine | campus-spine2 | Ethernet2 |
| leaf | campus-leaf3 | Ethernet49/1 | spine | campus-spine1 | Ethernet3 |
| leaf | campus-leaf3 | Ethernet50/1 | spine | campus-spine2 | Ethernet3 |
| leaf | campus-leaf3 | Ethernet55/1 | mlag_peer | campus-leaf4 | Ethernet55/1 |
| leaf | campus-leaf3 | Ethernet56/1 | mlag_peer | campus-leaf4 | Ethernet56/1 |
| leaf | campus-leaf4 | Ethernet49/1 | spine | campus-spine1 | Ethernet4 |
| leaf | campus-leaf4 | Ethernet50/1 | spine | campus-spine2 | Ethernet4 |

## Fabric IP Allocation

### Fabric Point-To-Point Links

| Uplink IPv4 Pool | Available Addresses | Assigned addresses | Assigned Address % |
| ---------------- | ------------------- | ------------------ | ------------------ |

### Point-To-Point Links Node Allocation

| Node | Node Interface | Node IP Address | Peer Node | Peer Interface | Peer IP Address |
| ---- | -------------- | --------------- | --------- | -------------- | --------------- |

### Loopback Interfaces (BGP EVPN Peering)

| Loopback Pool | Available Addresses | Assigned addresses | Assigned Address % |
| ------------- | ------------------- | ------------------ | ------------------ |
| 10.3.255.0/24 | 256 | 2 | 0.79 % |

### Loopback0 Interfaces Node Allocation

| POD | Node | Loopback0 |
| --- | ---- | --------- |
| CAMPUS_FABRIC | campus-spine1 | 10.3.255.1/32 |
| CAMPUS_FABRIC | campus-spine2 | 10.3.255.2/32 |

### VTEP Loopback VXLAN Tunnel Source Interfaces (VTEPs Only)

| VTEP Loopback Pool | Available Addresses | Assigned addresses | Assigned Address % |
| ------------------ | ------------------- | ------------------ | ------------------ |

### VTEP Loopback Node allocation

| POD | Node | Loopback1 |
| --- | ---- | --------- |
