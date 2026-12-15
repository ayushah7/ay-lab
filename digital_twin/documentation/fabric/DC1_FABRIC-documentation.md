# DC1_FABRIC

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
| DC1_FABRIC | l3leaf | dc1-bord1 | 192.168.0.16/24 | 7280SR3-48YC8 | Provisioned | - |
| DC1_FABRIC | l3leaf | dc1-bord2 | 192.168.0.17/24 | 7280SR3-48YC8 | Provisioned | - |
| DC1_FABRIC | l3leaf | dc1-leaf1 | 192.168.0.12/24 | 7050SX3-48YC8 | Provisioned | - |
| DC1_FABRIC | l3leaf | dc1-leaf2 | 192.168.0.13/24 | 7050SX3-48YC8 | Provisioned | - |
| DC1_FABRIC | l3leaf | dc1-leaf3 | 192.168.0.14/24 | 7050SX3-48YC8 | Provisioned | - |
| DC1_FABRIC | l3leaf | dc1-leaf4 | 192.168.0.15/24 | 7050SX3-48YC8 | Provisioned | - |
| DC1_FABRIC | l2leaf | dc1-oleaf1 | 192.168.0.18/24 | 720XP-48Y6 | Provisioned | - |
| DC1_FABRIC | l2leaf | dc1-oleaf2 | 192.168.0.19/24 | 720XP-48Y6 | Provisioned | - |
| DC1_FABRIC | spine | dc1-spine1 | 192.168.0.10/24 | 7500R3 | Provisioned | - |
| DC1_FABRIC | spine | dc1-spine2 | 192.168.0.11/24 | 7500R3 | Provisioned | - |

> Provision status is based on Ansible inventory declaration and do not represent real status from CloudVision.

### Fabric Switches with inband Management IP

| POD | Type | Node | Management IP | Inband Interface |
| --- | ---- | ---- | ------------- | ---------------- |

## Fabric Topology

| Type | Node | Node Interface | Peer Type | Peer Node | Peer Interface |
| ---- | ---- | -------------- | --------- | --------- | -------------- |
| l3leaf | dc1-bord1 | Ethernet49/1 | spine | dc1-spine1 | Ethernet5 |
| l3leaf | dc1-bord1 | Ethernet50/1 | spine | dc1-spine2 | Ethernet5 |
| l3leaf | dc1-bord1 | Ethernet55/1 | mlag_peer | dc1-bord2 | Ethernet55/1 |
| l3leaf | dc1-bord1 | Ethernet56/1 | mlag_peer | dc1-bord2 | Ethernet56/1 |
| l3leaf | dc1-bord2 | Ethernet49/1 | spine | dc1-spine1 | Ethernet6 |
| l3leaf | dc1-bord2 | Ethernet50/1 | spine | dc1-spine2 | Ethernet6 |
| l3leaf | dc1-leaf1 | Ethernet49/1 | spine | dc1-spine1 | Ethernet1 |
| l3leaf | dc1-leaf1 | Ethernet50/1 | spine | dc1-spine2 | Ethernet1 |
| l3leaf | dc1-leaf1 | Ethernet55/1 | mlag_peer | dc1-leaf2 | Ethernet55/1 |
| l3leaf | dc1-leaf1 | Ethernet56/1 | mlag_peer | dc1-leaf2 | Ethernet56/1 |
| l3leaf | dc1-leaf2 | Ethernet49/1 | spine | dc1-spine1 | Ethernet2 |
| l3leaf | dc1-leaf2 | Ethernet50/1 | spine | dc1-spine2 | Ethernet2 |
| l3leaf | dc1-leaf3 | Ethernet7 | l2leaf | dc1-oleaf1 | Ethernet49/1 |
| l3leaf | dc1-leaf3 | Ethernet8 | l2leaf | dc1-oleaf2 | Ethernet49/1 |
| l3leaf | dc1-leaf3 | Ethernet49/1 | spine | dc1-spine1 | Ethernet3 |
| l3leaf | dc1-leaf3 | Ethernet50/1 | spine | dc1-spine2 | Ethernet3 |
| l3leaf | dc1-leaf3 | Ethernet55/1 | mlag_peer | dc1-leaf4 | Ethernet55/1 |
| l3leaf | dc1-leaf3 | Ethernet56/1 | mlag_peer | dc1-leaf4 | Ethernet56/1 |
| l3leaf | dc1-leaf4 | Ethernet7 | l2leaf | dc1-oleaf1 | Ethernet50/1 |
| l3leaf | dc1-leaf4 | Ethernet8 | l2leaf | dc1-oleaf2 | Ethernet50/1 |
| l3leaf | dc1-leaf4 | Ethernet49/1 | spine | dc1-spine1 | Ethernet4 |
| l3leaf | dc1-leaf4 | Ethernet50/1 | spine | dc1-spine2 | Ethernet4 |

## Fabric IP Allocation

### Fabric Point-To-Point Links

| Uplink IPv4 Pool | Available Addresses | Assigned addresses | Assigned Address % |
| ---------------- | ------------------- | ------------------ | ------------------ |
| 10.1.0.0/24 | 256 | 24 | 9.38 % |

### Point-To-Point Links Node Allocation

| Node | Node Interface | Node IP Address | Peer Node | Peer Interface | Peer IP Address |
| ---- | -------------- | --------------- | --------- | -------------- | --------------- |
| dc1-bord1 | Ethernet49/1 | 10.1.0.25/31 | dc1-spine1 | Ethernet5 | 10.1.0.24/31 |
| dc1-bord1 | Ethernet50/1 | 10.1.0.27/31 | dc1-spine2 | Ethernet5 | 10.1.0.26/31 |
| dc1-bord2 | Ethernet49/1 | 10.1.0.29/31 | dc1-spine1 | Ethernet6 | 10.1.0.28/31 |
| dc1-bord2 | Ethernet50/1 | 10.1.0.31/31 | dc1-spine2 | Ethernet6 | 10.1.0.30/31 |
| dc1-leaf1 | Ethernet49/1 | 10.1.0.9/31 | dc1-spine1 | Ethernet1 | 10.1.0.8/31 |
| dc1-leaf1 | Ethernet50/1 | 10.1.0.11/31 | dc1-spine2 | Ethernet1 | 10.1.0.10/31 |
| dc1-leaf2 | Ethernet49/1 | 10.1.0.13/31 | dc1-spine1 | Ethernet2 | 10.1.0.12/31 |
| dc1-leaf2 | Ethernet50/1 | 10.1.0.15/31 | dc1-spine2 | Ethernet2 | 10.1.0.14/31 |
| dc1-leaf3 | Ethernet49/1 | 10.1.0.17/31 | dc1-spine1 | Ethernet3 | 10.1.0.16/31 |
| dc1-leaf3 | Ethernet50/1 | 10.1.0.19/31 | dc1-spine2 | Ethernet3 | 10.1.0.18/31 |
| dc1-leaf4 | Ethernet49/1 | 10.1.0.21/31 | dc1-spine1 | Ethernet4 | 10.1.0.20/31 |
| dc1-leaf4 | Ethernet50/1 | 10.1.0.23/31 | dc1-spine2 | Ethernet4 | 10.1.0.22/31 |

### Loopback Interfaces (BGP EVPN Peering)

| Loopback Pool | Available Addresses | Assigned addresses | Assigned Address % |
| ------------- | ------------------- | ------------------ | ------------------ |
| 10.1.255.0/24 | 256 | 8 | 3.13 % |

### Loopback0 Interfaces Node Allocation

| POD | Node | Loopback0 |
| --- | ---- | --------- |
| DC1_FABRIC | dc1-bord1 | 10.1.255.9/32 |
| DC1_FABRIC | dc1-bord2 | 10.1.255.10/32 |
| DC1_FABRIC | dc1-leaf1 | 10.1.255.5/32 |
| DC1_FABRIC | dc1-leaf2 | 10.1.255.6/32 |
| DC1_FABRIC | dc1-leaf3 | 10.1.255.7/32 |
| DC1_FABRIC | dc1-leaf4 | 10.1.255.8/32 |
| DC1_FABRIC | dc1-spine1 | 10.1.255.1/32 |
| DC1_FABRIC | dc1-spine2 | 10.1.255.2/32 |

### VTEP Loopback VXLAN Tunnel Source Interfaces (VTEPs Only)

| VTEP Loopback Pool | Available Addresses | Assigned addresses | Assigned Address % |
| ------------------ | ------------------- | ------------------ | ------------------ |
| 10.1.254.0/24 | 256 | 6 | 2.35 % |

### VTEP Loopback Node allocation

| POD | Node | Loopback1 |
| --- | ---- | --------- |
| DC1_FABRIC | dc1-bord1 | 10.1.254.9/32 |
| DC1_FABRIC | dc1-bord2 | 10.1.254.9/32 |
| DC1_FABRIC | dc1-leaf1 | 10.1.254.5/32 |
| DC1_FABRIC | dc1-leaf2 | 10.1.254.5/32 |
| DC1_FABRIC | dc1-leaf3 | 10.1.254.7/32 |
| DC1_FABRIC | dc1-leaf4 | 10.1.254.7/32 |
